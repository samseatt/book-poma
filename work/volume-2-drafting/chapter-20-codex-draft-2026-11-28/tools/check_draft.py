"""Validate a working draft without registering it as the canonical manuscript."""
from pathlib import Path
from collections import Counter
from urllib.parse import unquote, urlsplit
import difflib, hashlib, importlib.util, json, re, subprocess, sys
sys.dont_write_bytecode = True
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
REPO=Path('/Users/samseatt/projects/book-poma')
PANDOC='/Applications/quarto/bin/tools/pandoc'
path=ROOT/'20-chapter.md'
text=path.read_text()
incoming=(ROOT/'inputs/incoming-chapter-20.md').read_text()
provenance=json.loads((ROOT/'provenance.json').read_text())
errors=[]
spec=importlib.util.spec_from_file_location('poma_check',REPO/'work/editorial-tools/check_manuscript.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
definitions,refs,duplicates,missing,unused=module.note_inventory(text)
for label, vals in [('duplicate definitions',duplicates),('missing definitions',missing),('unused notes',unused)]:
    if vals: errors.append({label:vals})
if definitions!=list(dict.fromkeys(refs)): errors.append('Notes not in first-use order')
inc_notes=module.note_inventory(incoming)[0]
if set(inc_notes)-set(definitions): errors.append('Incoming note IDs lost')
other_collisions=[]
for p in (REPO/'manuscripts').rglob('*.md'):
    if p==REPO/'manuscripts/volume-2/20-chapter.md': continue
    shared=set(definitions)&set(module.note_inventory(p.read_text())[0])
    if shared: other_collisions.append({'path':str(p),'ids':sorted(shared)})
if other_collisions: errors.append({'other_unit_note_collisions':other_collisions})
comment=lambda s:Counter(re.findall(r'<!--.*?-->',s,re.S))
if comment(incoming)-comment(text): errors.append('Incoming comments lost')
ending='The next interlude goes inside them: how today\'s AI systems and agents are actually built, from the models at their core to the memory, tools and orchestration around them, and what it means to give a machine not only power, but agency.'
if ending not in text or ending not in incoming: errors.append('Protected final sentence changed')
if text.split('## The Tool Before the Trap')[0]!=(ROOT/'checks/repaired-opening.md').read_text():
    errors.append('Opening differs from logged repaired opening')
outputs=[]
for target in ('json','html'):
    cmd=[PANDOC,'--from=markdown','--to='+target,str(path)]
    if target=='html': cmd.append('--mathjax')
    r=subprocess.run(cmd,text=True,capture_output=True,check=True)
    if r.stderr.strip(): errors.append({'pandoc_stderr':r.stderr})
    outputs.append(r.stdout)
parsed=list(module.nodes(json.loads(outputs[0])))
notes=sum(n['t']=='Note' for n in parsed)
math=sum(n['t']=='Math' and n['c'][0]['t']=='DisplayMath' for n in parsed)
if notes!=len(refs): errors.append('Pandoc footnote count differs')
if len(re.findall('role="doc-backlink"',outputs[1]))!=notes: errors.append('Footnote backlinks differ')
if re.search(r'\[\^[^\]]+\]',outputs[1]): errors.append('Raw footnote syntax in HTML')
if math!=1: errors.append('Expected one display equation')
images=[]
for n in parsed:
    if n['t']!='Image': continue
    url=n['c'][-1][0]; parts=urlsplit(url)
    images.append(url)
    if not parts.scheme and not (ROOT/unquote(parts.path)).exists(): errors.append('Missing image '+url)
ET.parse(ROOT/'assets/20-chapter/change-boundary.svg')
speed=1/(.05+.95/1000)
if round(speed,2)!=19.63: errors.append('Amdahl arithmetic')
changed=[]
for rel,sha in provenance['canon_hashes'].items():
    p=REPO/rel
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=sha: changed.append(rel)
if changed: errors.append({'canonical_files_changed_since_start':changed})
for row in provenance['inputs']:
    if hashlib.sha256((ROOT/row['snapshot']).read_bytes()).hexdigest()!=row['sha256']: errors.append('Input snapshot changed '+row['snapshot'])
body=text.split('<!-- SOURCE NOTES')[0]
body=re.sub(r'<!--.*?-->','',body,flags=re.S)
words=len(re.findall(r"\b[\w]+(?:['’–-][\w]+)*\b",body))
report={'status':'working draft; not canonical adoption','passed':not errors,'body_words_approx':words,'notes':notes,'incoming_note_ids_retained':len(inc_notes),'display_equations':math,'images':images,'incoming_comments_retained':sum(comment(incoming).values()),'amdahl_speedup':speed,'amdahl_ceiling':20,'canonical_hashes_checked':len(provenance['canon_hashes']),'other_unit_note_collisions':other_collisions,'errors':errors}
(ROOT/'checks/draft-check.json').write_text(json.dumps(report,indent=2)+'\n')
(ROOT/'checks/incoming-to-draft.diff').write_text(''.join(difflib.unified_diff(incoming.splitlines(True),text.splitlines(True),fromfile='incoming-chapter-20.md',tofile='20-chapter.md')))
print(json.dumps(report,indent=2))
raise SystemExit(bool(errors))
