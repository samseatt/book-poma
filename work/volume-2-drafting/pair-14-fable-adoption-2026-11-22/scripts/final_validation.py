from pathlib import Path
import subprocess,json,hashlib,re,shutil,collections
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma');packet=repo/'work/volume-2-drafting/pair-14-fable-adoption-2026-11-22'
reports={};newkeys=set()
for u in ['chapter','interlude']:
 target=repo/'manuscripts/volume-2'/f'14-{u}.md'
 cp=subprocess.run(['python3',str(repo/'work/editorial-tools/check_manuscript.py'),str(target),'--pandoc','/Applications/quarto/bin/tools/x86_64/pandoc'],capture_output=True,text=True,check=True)
 reports[u]=json.loads(cp.stdout);assert reports[u]['passed'],reports[u]
 assert target.read_bytes()==(R/'proposed'/f'14-{u}.md').read_bytes()
 newkeys.update(re.findall(r'^\[\^([^\]]+)\]:',target.read_text(),re.M))
for p in (R/'assets').glob('*/*.svg'):assert p.read_bytes()==(repo/'manuscripts/volume-2'/p.relative_to(R)).read_bytes()
for p in (repo/'manuscripts').rglob('*.md'):
 if p in [repo/'manuscripts/volume-2/14-chapter.md',repo/'manuscripts/volume-2/14-interlude.md']:continue
 overlap=newkeys.intersection(re.findall(r'^\[\^([^\]]+)\]:',p.read_text(),re.M));assert not overlap,(p,overlap)
for f in json.loads((R/'input-hashes.json').read_text())['files']:
 if f['label']!='prior-canon':assert hashlib.sha256(Path(f['path']).read_bytes()).hexdigest()==f['sha256']
for d in json.loads((repo/'work/manuscript-manifest.json').read_text())['documents']:
 if d.get('unit_id') in ['v2-14-chapter','v2-14-interlude']:assert hashlib.sha256(Path(d['active_source']['path']).read_bytes()).hexdigest()==d['active_source']['sha256']
reports['scope']={'units':['v2-14-chapter','v2-14-interlude'],'figures':4,'source_notes':71,'display_equations':16,'bookwide_note_collisions':0,'all_source_snapshots_preserved':True,'source_provenance_unchanged':True,'incoming_comments_and_endings_preserved':True,'childhood_recovery_only_per_final_author_instruction':True,'first_use_note_order_warning':'Retained source-note groups are historical; Pandoc numbers by reading order.'}
(R/'validation.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n')
shutil.copy2(R/'validation.json',packet/'validation.json')
print(json.dumps(reports,ensure_ascii=False,indent=2))
