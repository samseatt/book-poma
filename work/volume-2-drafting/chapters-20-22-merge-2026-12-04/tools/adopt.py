"""Guarded adoption. Run only after editorial/source/visual checks."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

PACKET = Path(__file__).resolve().parents[1]
REPO = Path('/Users/samseatt/projects/book-poma')
TARGET = REPO/'work/volume-2-drafting/chapters-20-22-merge-2026-12-04'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def git(*args): return subprocess.check_output(['git',*args], cwd=REPO, text=True).strip()
inputs = json.loads((PACKET/'inputs.json').read_text())
assert git('rev-parse','HEAD') == inputs['head'], 'HEAD changed; inspect before adoption'
assert not git('status','--porcelain'), 'Working tree changed; inspect before adoption'
assert not TARGET.exists(), 'Adoption packet already exists'
for item in inputs['inputs']:
    assert sha(Path(item['source'])) == item['sha256'], item['source']
    if 'unit' in item:
        assert sha(REPO/f"manuscripts/volume-2/{item['unit']}-chapter.md") == item['prior_canon_sha256']

index = REPO/'manuscripts/front-matter/index.md'
ledger = REPO/'work/SPECULATION_LEDGER.md'
journal = REPO/'work/journal/volume-2.md'
manifest = REPO/'work/manuscript-manifest.json'
records = [index, ledger, journal, manifest]
inputs['supporting_files_before'] = {str(f.relative_to(REPO)):sha(f) for f in records}
(PACKET/'inputs.json').write_text(json.dumps(inputs,indent=2)+'\n')
old_index = 'ALIGNMENT. The diagnostic volume pauses to examine alignment: whether objectives, measurements, decisions and consequences belong to the same effort. Reflection and correction turn its opportunity signals into a basis for choosing what deserves to be built.'
new_index = 'ALIGNMENT. Pause, alignment, augmentation and assurance bring the diagnostic spine to a reckoning: what deserves to proceed, how human and machine can improve one another, and what evidence would justify trusting the partnership. Its intelligence matters alongside the powers to challenge, interrupt and repair it.'
assert index.read_text().count(old_index)==1
assert '## S058 ' not in ledger.read_text() and '## V2-042 ' not in journal.read_text()
(PACKET/'checks/index-before.md').write_text(old_index+'\n')
(PACKET/'checks/index-after.md').write_text(new_index+'\n')
for n in (20,21,22):
    shutil.copy2(PACKET/f'proposed/{n}-chapter.md',REPO/f'manuscripts/volume-2/{n}-chapter.md')
    destination = REPO/f'manuscripts/volume-2/assets/{n}-chapter'
    destination.mkdir(parents=True,exist_ok=True)
    for svg in (PACKET/f'assets/{n}-chapter').glob('*.svg'):
        assert not (destination/svg.name).exists(), 'Existing canonical drawing needs review'
        shutil.copy2(svg,destination/svg.name)
index.write_text(index.read_text().replace(old_index,new_index))
ledger.write_text(ledger.read_text().rstrip()+'\n\n'+(PACKET/'SPECULATION_ADDITIONS.md').read_text().strip()+'\n')
journal.write_text(journal.read_text().rstrip()+'\n\n'+(PACKET/'JOURNAL_ADDITION.md').read_text().strip()+'\n')

data=json.loads(manifest.read_text()); updated=[]
paths={str(REPO/f'manuscripts/volume-2/{n}-chapter.md') for n in (20,21,22)}|{str(index)}
for item in data['documents']:
    active=item.get('active_source',{})
    if active.get('path') in paths:
        before=active.get('sha256'); active['sha256']=sha(Path(active['path']))
        updated.append({'unit':item['unit_id'],'path':active['path'],'before':before,'after':active['sha256']})
assert len(updated)==4, updated
manifest.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
(PACKET/'checks/manifest-update.json').write_text(json.dumps(updated,indent=2)+'\n')
shutil.copytree(PACKET,TARGET)
print('Adopted three chapters, three diagrams, C22 index description, journal and speculation entries.')
print(TARGET)
