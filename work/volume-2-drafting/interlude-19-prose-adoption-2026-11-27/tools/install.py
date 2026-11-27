from pathlib import Path
import hashlib,json,shutil,difflib
S=Path(__file__).resolve().parents[1];R=Path('/Users/samseatt/projects/book-poma')
P=R/'work/volume-2-drafting/interlude-19-prose-adoption-2026-11-27'
assert not P.exists(),'Already installed; inspect before repeating.'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,item in json.loads((S/'inputs/provenance.json').read_text()).items():
 if isinstance(item,dict):assert sha(Path(item['source']))==item['sha256'],f'Changed source: {name}'
oldassets=S/'inputs/prior-assets';oldassets.mkdir(exist_ok=True)
for f in (R/'manuscripts/volume-2/assets/19-interlude').glob('*.svg'):shutil.copy2(f,oldassets/f.name)
mf=R/'work/manuscript-manifest.json';before=mf.read_text();m=json.loads(before)
found=False
for d in m['documents']:
 if d['unit_id']=='v2-19-interlude':
  d['active_source']['sha256']=sha(S/'19-interlude.md');found=True
assert found
after=json.dumps(m,ensure_ascii=False,indent=2)+'\n'
(S/'diffs/manifest.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='manifest/before',tofile='manifest/after')))
j=R/'work/journal/volume-2.md';jt=j.read_text();assert '## V2-037 ' not in jt
jt=jt.rstrip()+'\n\n'+(S/'JOURNAL_ADDITION.md').read_text().strip()+'\n'
shutil.copytree(S,P,ignore=shutil.ignore_patterns('__pycache__','.DS_Store'))
for f in (P/'checks').glob('*.html'):
 f.write_text(f.read_text().replace((S/'assets/19-interlude').as_uri()+'/', '../assets/19-interlude/'))
shutil.copy2(S/'19-interlude.md',R/'manuscripts/volume-2/19-interlude.md')
for f in (S/'assets/19-interlude').glob('*.svg'):shutil.copy2(f,R/'manuscripts/volume-2/assets/19-interlude'/f.name)
mf.write_text(after);j.write_text(jt)
print('Installed reviewed prose and five figures:',P)
