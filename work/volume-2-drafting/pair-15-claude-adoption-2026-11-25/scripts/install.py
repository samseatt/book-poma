from pathlib import Path
import json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma')
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
guards=json.loads((R/'input-hashes.json').read_text());validation=json.loads((R/'validation.json').read_text())
for f in guards['files']:assert H(Path(f['path']))==f['sha256'],('Input changed',f['path'])
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()==guards['git_head'],'HEAD changed'
assert not subprocess.check_output(['git','status','--porcelain'],cwd=repo,text=True).strip(),'Working tree changed; inspect before proceeding'
packet=repo/'work/volume-2-drafting/pair-15-claude-adoption-2026-11-25';assert not packet.exists()
for row in validation['manuscripts']:assert H(R/'proposed'/f"15-{row['unit']}.md")==row['sha256']
for row in validation['figures']:assert H(R/row['file'])==row['sha256']
assert '## S049 ' not in (repo/'work/SPECULATION_LEDGER.md').read_text()
assert '## V2-022 ' not in (repo/'work/journal/volume-2.md').read_text()
for u in ['chapter','interlude']:assert not (repo/'manuscripts/volume-2/assets'/f'15-{u}').exists()
shutil.copytree(R,packet,ignore=shutil.ignore_patterns('__pycache__'))
for u in ['chapter','interlude']:
 shutil.copy2(R/'proposed'/f'15-{u}.md',repo/'manuscripts/volume-2'/f'15-{u}.md')
 shutil.copytree(R/'assets'/f'15-{u}',repo/'manuscripts/volume-2/assets'/f'15-{u}')
p=repo/'work/manuscript-manifest.json';data=json.loads(p.read_text());updates=[]
for d in data['documents']:
 if d.get('unit_id') in ['v2-15-chapter','v2-15-interlude']:
  d['active_source']['sha256']=H(Path(d['active_source']['path']));updates.append(d['unit_id'])
assert len(updates)==2;p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for dest,src in [('work/SPECULATION_LEDGER.md','LEDGER_ADDITIONS.md'),('work/journal/volume-2.md','JOURNAL_ADDITION.md')]:
 p=repo/dest;p.write_text(p.read_text()+'\n'+(R/src).read_text())
subprocess.run(['git','diff','--check'],cwd=repo,check=True)
print('Installed two manuscripts, six vectors, adoption packet, ledger/journal and two manifest hashes. Not yet committed.')
