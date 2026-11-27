#!/usr/bin/env python3
"""Install only the author-authorized I19 editorial files after provenance checks."""
from pathlib import Path
import difflib
import hashlib
import json
import shutil

S = Path(__file__).resolve().parents[1]
R = Path('/Users/samseatt/projects/book-poma')
P = R / 'work/volume-2-drafting/interlude-19-codex-adoption-2026-11-27'
sha = lambda b: hashlib.sha256(b).hexdigest()
provenance = json.loads((S/'inputs/provenance.json').read_text())
for key, record in provenance.items():
    if not isinstance(record, dict): continue
    assert sha(Path(record['source']).read_bytes()) == record['sha256'], f'Changed source: {key}'
assert not P.exists(), 'Packet already installed; inspect before rerunning.'
target = R/'manuscripts/volume-2/19-interlude.md'
index = R/'manuscripts/front-matter/index.md'
old_index = index.read_text()
old_sentence = 'Diagnostic and therapeutic mechanisms lead to a proposal for care that observes and responds fast enough to keep pace with the disease.'
new_sentence = 'Diagnostic and therapeutic mechanisms lead into computational oncology, then a wager: can intervention make cancer reveal itself, and make concealment cost it something it needs?'
assert old_index.count(old_sentence) == 1
new_index = old_index.replace(old_sentence, new_sentence)

journal = R/'work/journal/volume-2.md'
ledger = R/'work/SPECULATION_LEDGER.md'
assert '## V2-036 ' not in journal.read_text()
assert '## S057 ' not in ledger.read_text()
new_journal = journal.read_text().rstrip()+'\n\n'+(S/'JOURNAL_ADDITION.md').read_text().strip()+'\n'
new_ledger = ledger.read_text().rstrip()+'\n\n'+(S/'SPECULATION_ADDITION.md').read_text().strip()+'\n'
manifest_file = R/'work/manuscript-manifest.json'
old_manifest = manifest_file.read_text()
manifest = json.loads(old_manifest)
new_text = (S/'19-interlude.md').read_text()
changes = []
for entry in manifest['documents']:
    if entry['unit_id'] in ['index','v2-19-interlude']:
        old_hash = entry['active_source']['sha256']
        new_hash = sha((new_index if entry['unit_id']=='index' else new_text).encode())
        entry['active_source']['sha256'] = new_hash
        changes.append({'unit':entry['unit_id'],'before':old_hash,'after':new_hash})
assert len(changes)==2
new_manifest=json.dumps(manifest,ensure_ascii=False,indent=2)+'\n'

diff_dir=S/'diffs';diff_dir.mkdir(exist_ok=True)
def diff(a,b,name):
    (diff_dir/name).write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='before/'+name,tofile='after/'+name)))
diff((S/'inputs/prior-canon.md').read_text(),new_text,'prior-canon-to-adopted.diff')
diff((S/'inputs/fable-interlude-19.md').read_text(),new_text,'fable-to-adopted.diff')
diff((S/'inputs/fable-interlude-19-superseded.md').read_text(),(S/'inputs/fable-interlude-19.md').read_text(),'superseded-to-latest.diff')
diff(old_index,new_index,'index.diff')
diff(old_manifest,new_manifest,'manifest.diff')
(S/'checks/manifest-update.json').write_text(json.dumps(changes,indent=2)+'\n')

shutil.copytree(S,P,ignore=shutil.ignore_patterns('__pycache__','.DS_Store'))
target.write_text(new_text)
index.write_text(new_index)
shutil.copytree(S/'assets/19-interlude',R/'manuscripts/volume-2/assets/19-interlude',dirs_exist_ok=False)
journal.write_text(new_journal)
ledger.write_text(new_ledger)
manifest_file.write_text(new_manifest)
print(json.dumps({'packet':str(P),'target':str(target),'manifest':changes},indent=2))
