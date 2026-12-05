from pathlib import Path
import hashlib, json, re, subprocess, xml.etree.ElementTree as ET

root = Path(__file__).parent
repo = Path('/Users/samseatt/projects/book-poma')
incoming = root / 'inputs/incoming-interlude-20.md'
if not incoming.exists():
    (root/'inputs').mkdir(exist_ok=True)
    incoming.write_bytes((root/'incoming-interlude-20.md').read_bytes())
source = incoming.read_text()
body = (root/'body.md').read_text()
opening = source.split('## Whose Plan Is Running?')[0]
comments = re.findall(r'<!--.*?-->',source,re.S)
editorial = '<!-- CODEX HANDOFF DRAFT 2026-12-05: Not adopted into canon. C01–C11 delimit substantive new/rebuilt writing for Claude’s prose pass. The Paris vignette and final Mneme/Logos exchange remain verbatim from the incoming draft. See README and handoff. -->\n\n'
heritage = '\n<!-- INHERITED COMMENT HISTORY: The following original requests are preserved as provenance. The agent loop is now Figure 20.2; the repeated retrieval and generic agent-graph diagrams are not requested for this revision. The old Bob marker and blanket source reminder are historical; the accompanying source audit records this draft’s checks. -->\n\n'+'\n\n'.join(comments[1:])+'\n\n'
full = opening+editorial+body+heritage+(root/'footnotes.md').read_text()
(root/'20-interlude.md').write_text(full)
visible = re.sub(r'<!--.*?-->','',full,flags=re.S)
defs = re.findall(r'^\[\^([^\]]+)\]:',visible,re.M)
prose = re.sub(r'^\[\^[^\]]+\]:.*(?:\n(?!\n).*)*','',visible,flags=re.M)
refs = re.findall(r'\[\^([^\]]+)\]',prose)
assert set(refs)==set(defs), (set(refs)-set(defs),set(defs)-set(refs))
assert len(defs)==len(set(defs))
assert full.startswith(opening)
assert all(c in full for c in comments)
closing = source[source.index('> ***Mneme:** I remember machines'):].split('<!-- SOURCE NOTES')[0].strip()
# The source's footnotes follow the SOURCE NOTES comment.
assert closing in full
assert len(re.findall(r'<!-- CODEX DRAFT 2026-12-05, C\d\d:',full))==11
for block in re.findall(r'```json\n(.*?)\n```',full,re.S): json.loads(block)
assert round(0.95**20,3)==0.358
svg = root/'assets/20-interlude/worker-and-workshop.svg'
ET.parse(svg)
assert 'Figure 20.2' in svg.read_text()
assert 'Figure 20.1' in (repo/'manuscripts/volume-2/20-chapter.md').read_text()

validation = root/'validation'; validation.mkdir(exist_ok=True)
pandoc='/Applications/quarto/bin/tools/pandoc'
subprocess.run([pandoc,str(root/'20-interlude.md'),'-f','markdown','-t','json','-o',str(validation/'draft-ast.json')],check=True)
ast=json.loads((validation/'draft-ast.json').read_text())
def nodes(o,kind):
    if isinstance(o,dict):
        if o.get('t')==kind: yield o
        for v in o.values(): yield from nodes(v,kind)
    elif isinstance(o,list):
        for v in o: yield from nodes(v,kind)
assert len(list(nodes(ast,'CodeBlock')))==2
assert len(list(nodes(ast,'Math')))==1
assert len(list(nodes(ast,'Image')))==3
assert len(list(nodes(ast,'Note')))>=24

source_now=repo/'claude/drafts/interlude-20.md'
assert source_now.read_bytes()==incoming.read_bytes(), 'Incoming draft changed during drafting'
canon=repo/'manuscripts/volume-2/20-interlude.md'
assert hashlib.sha256(canon.read_bytes()).hexdigest()=='768f0dcde994707ba3ddb5e03134e1950307fc8d7b2f0543db5c923ca9e48bdd', 'Canonical source changed'
checks={
 'date':'2026-12-05','status':'draft only; canon unchanged',
 'input_sha256':hashlib.sha256(incoming.read_bytes()).hexdigest(),
 'canonical_sha256':hashlib.sha256(canon.read_bytes()).hexdigest(),
 'draft_sha256':hashlib.sha256((root/'20-interlude.md').read_bytes()).hexdigest(),
 'vignette':'verbatim','closing':'verbatim','inherited_comments_preserved':len(comments),
 'revision_markers':11,'footnote_definitions':len(defs),'unresolved_footnotes':0,
 'json_example':'parsed; illustrative, not executed','independent_step_probability':0.95**20,
 'pandoc':'parsed successfully: 2 code blocks, 1 equation, 3 images including shared decorations',
 'figure':'SVG parsed; Chrome render visually inspected; no clipping or crossed labels',
 'experiment':'DGM not executed; reported results checked against sources',
 'print_layout':'deferred until canonical adoption/publisher build',
}
(validation/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
(root/'inputs/deprecated-canonical-interlude-20.md').write_bytes(canon.read_bytes())
print(json.dumps(checks,indent=2))
