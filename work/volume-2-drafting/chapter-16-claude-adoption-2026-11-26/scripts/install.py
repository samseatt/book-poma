from pathlib import Path
import json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma');H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=json.loads((R/'validation.json').read_text())
for path,rec in json.loads((R/'input-hashes.json').read_text()).items():assert H(Path(path))==rec['sha256'],('Input changed',path)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True)==(R/'head.txt').read_text(),'HEAD changed'
assert not subprocess.check_output(['git','status','--porcelain'],cwd=repo,text=True).strip(),'Working tree changed; inspect first'
assert H(R/'proposed/16-chapter.md')==checks['chapter_sha256']
for row in checks['figures']:assert H(R/row['file'])==row['sha256']
packet=repo/'work/volume-2-drafting/chapter-16-claude-adoption-2026-11-26';assets=repo/'manuscripts/volume-2/assets/16-chapter'
assert not packet.exists() and not assets.exists()
assert '## S051 ' not in (repo/'work/SPECULATION_LEDGER.md').read_text()
assert '## V2-024 ' not in (repo/'work/journal/volume-2.md').read_text()
shutil.copytree(R,packet,ignore=shutil.ignore_patterns('__pycache__','einstein-1946-correspondence.pdf'))
shutil.copy2(R/'proposed/16-chapter.md',repo/'manuscripts/volume-2/16-chapter.md');shutil.copytree(R/'assets',assets)
p=repo/'work/manuscript-manifest.json';d=json.loads(p.read_text());found=[]
for x in d['documents']:
 if x.get('unit_id')=='v2-16-chapter':x['active_source']['sha256']=checks['chapter_sha256'];found.append(x['unit_id'])
assert len(found)==1;p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
for dest,add in [('work/SPECULATION_LEDGER.md','LEDGER_ADDITION.md'),('work/journal/volume-2.md','JOURNAL_ADDITION.md')]:
 p=repo/dest;p.write_text(p.read_text()+'\n'+(R/add).read_text())
subprocess.run(['git','diff','--check'],cwd=repo,check=True)
print('Installed Chapter 16, four assets, adoption packet, S051, V2-024 and active-source hash. Not yet committed.')
