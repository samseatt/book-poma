from pathlib import Path
import json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma')
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
guards=json.loads((R/'input-hashes.json').read_text())
for f in guards['files']:assert H(Path(f['path']))==f['sha256'],('Input changed during review',f['path'])
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
assert head==guards['git_head'],('Commit moved during review',head)
assert not subprocess.check_output(['git','status','--porcelain'],cwd=repo,text=True).strip(),'Uncommitted changes arrived; inspect before adoption.'
packet=repo/'work/volume-2-drafting/pair-13-fable-adoption-2026-11-22'
assert not packet.exists()
assert '## S045 ' not in (repo/'work/SPECULATION_LEDGER.md').read_text()
assert '## V2-020 ' not in (repo/'work/journal/volume-2.md').read_text()
shutil.copytree(R,packet,ignore=shutil.ignore_patterns('research','__pycache__'))
for unit in ['chapter','interlude']:
 shutil.copy2(R/'proposed'/f'13-{unit}.md',repo/'manuscripts/volume-2'/f'13-{unit}.md')
 src=R/'assets'/f'13-{unit}';dst=repo/'manuscripts/volume-2/assets'/f'13-{unit}'
 assert not dst.exists(),dst
 shutil.copytree(src,dst)
p=repo/'work/manuscript-manifest.json';data=json.loads(p.read_text());before=json.loads(p.read_text());updated=[]
for d in data['documents']:
 if d.get('unit_id') in ['v2-13-chapter','v2-13-interlude']:
  d['active_source']['sha256']=H(Path(d['active_source']['path']));updated.append(d['unit_id'])
assert len(updated)==2
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for name,extra in [('work/SPECULATION_LEDGER.md','LEDGER_ADDITIONS.md'),('work/journal/volume-2.md','JOURNAL_ADDITION.md')]:
 p=repo/name;p.write_text(p.read_text()+'\n'+(R/extra).read_text())
print('Installed rung 13 drafts, three figures, adoption packet, ledger/journal and two manifest hashes.')
