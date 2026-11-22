from pathlib import Path
import json,hashlib,shutil,subprocess
R=Path(__file__).resolve().parents[1];repo=Path('/Users/samseatt/projects/book-poma')
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
guards=json.loads((R/'input-hashes.json').read_text())
for f in guards['files']:assert H(Path(f['path']))==f['sha256'],('Input changed during review',f['path'])
assert H(repo/'work/VOLUME_CLOSING_MOVEMENTS.md')==guards['unrelated_edit_sha256']
packet=repo/'work/volume-2-drafting/pair-12-fable-adoption-2026-11-22'
assert not packet.exists()
# Failed search candidates remain scratch; verified metadata and original inputs are retained.
shutil.copytree(R,packet,ignore=shutil.ignore_patterns('crossref-metadata.json','queries.json','check_metadata.py','__pycache__'))
for unit in ['chapter','interlude']:
 shutil.copy2(R/'proposed'/f'12-{unit}.md',repo/'manuscripts/volume-2'/f'12-{unit}.md')
 src=R/'assets'/f'12-{unit}';dst=repo/'manuscripts/volume-2/assets'/f'12-{unit}'
 assert not dst.exists(),dst
 shutil.copytree(src,dst)
p=repo/'work/manuscript-manifest.json';data=json.loads(p.read_text())
updated=[]
for d in data['documents']:
 if d.get('unit_id') in ['v2-12-chapter','v2-12-interlude']:
  d['active_source']['sha256']=H(Path(d['active_source']['path']));updated.append(d['unit_id'])
assert len(updated)==2
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
p=repo/'work/SPECULATION_LEDGER.md';s=p.read_text();assert '## S043 ' not in s
s+='''

## S043 Success that spends the capacity to reorganize

**Location:** Chapter 12, Alice, “Always Six O'Clock”; Fable revision adopted 22 November 2026.

**Author's wager:** systems can sustain the same observable outputs and ordinary shock recovery while diverging in their remaining ability to revise rules or redistribute authority. Successful local workarounds can themselves consume that ability by removing pressure for collective reorganization. This is more specific than saying that busy institutions may be stagnant.

**Established footholds:** path dependence, rigidity, resilience and adaptive-capacity research supply related mechanisms; Meadows's leverage points and Scheffer's critical-transition work help frame the questions. None proves the proposed common measure or comparative prediction. Carroll's tea party sharpens the inquiry, not the evidence.

**Why speculative / useful next work:** define surviving routes to correction and reorganization independently of a later failure; distinguish depleted capacity from a rationally conserved stable arrangement; compare systems matched for outputs and ordinary recovery but differing in rule-revision capacity. Avoid claiming nobody has considered related constructs. The matched-system test is a research direction, not an operational metric yet.

**Related chapter interpretations:** Kramers–Wannier duality is exact in its specified model, not proof that institutional order implies relational disorder. Δ's enforcement/remainder direction and the social phase language remain proposed readings requiring their own variables and evidence. No arbitrary social temperature or order parameter is asserted to have been measured.

## S044 Time as a path-dependent ordering of change

**Location:** Interlude 12, Bob, “Time as the Ordering of Change”; Fable revision adopted 22 November 2026. Develops S014 and the earlier possibility-space wagers.

**Author's wager:** an adjacency relation among possibilities, with a still-undefined cheapness rule, might generate transitions whose path-dependent counts recover duration and whose accessible-state structure recovers an arrow. The chapter's growing entropy ceiling is a possible ingredient, not a derived beginning. Energy supplies a speed ceiling in established quantum theory; the wager seeks to explain the clock rather than merely use it.

**Established footholds:** relativistic proper time; Page–Wootters relational clocks; thermal-time and causal-set research; quantum speed limits; stationary-state/coherence distinctions. A hot stationary mixture need not spend its permitted dynamical budget. Causal sets and a graph's forks do not automatically supply Everett branching.

**Why speculative:** possibility alone supplies no transition rule, probability measure, adjacency or duration. An energy bound already uses time and does not derive it. A count must reproduce path dependence rather than one universal simultaneity; a census needs a measure and boundary conditions rather than labeling a preferred direction “future.” Recovering familiar equations only after importing those ingredients could amount to redescription. Clock-superposition experiments predicted on a classical curved background would constrain the proposal, not uniquely confirm it.

**Failure tests and next work:** specify cheapness without silently importing the physics to be explained; derive the proper-time comparisons and an arrow without supplying them in advance; distinguish predictions from ordinary quantum/relativistic clocks. Retain the author's loose black-hole/symmetry question, but no symmetry is identified yet and it currently explains nothing. The horizon is not the central singularity.

**S014 adoption follow-through:** the interlude now separates duration, direction and origin. The entropy-gap reading remains offered, while equal entropy changes can take different durations and the special beginning still needs explanation. This advances the obligation without closing it or deleting Chapter 1's thesis.
'''
p.write_text(s)
p=repo/'work/journal/volume-2.md';s=p.read_text();s+='''

## V2-019 — Rung 12 Fable return adopted

**22 November 2026 — completed.** Confirmed that both incoming files were revised after V2-018 and read the author's attached Fable status. Adopted the macrostate chapter and time interlude with the strengthened Alice and explicit Bob assumptions; no further author decision or substantial drafting round was required. Personal openings, humor, closing lines and incoming AI/DIAGRAM/OVERLAP comments remain intact. Prior canon's superseded OLD watch drafts and the integrated ADD instruction are archived exactly, not silently lost or treated as fresh memoir.

[Adoption packet](../volume-2-drafting/pair-12-fable-adoption-2026-11-22/README.md) records all local A/B corrections, source verification and diffs. Repairs distinguish laws from evolving geometry in the global-energy callback; quantum clocks on a classical curved background from full quantum gravity; duration/arrow/origin; allowed quantum speed from guaranteed activity; and standard theorem assumptions from unconditional claims. Bibliographic details and primary links were added, including the separate Hafele–Keating papers and mortality source. The manuscript has 67 resolved source notes. The possibility-space and social-reorganization wagers remain bold and expressly open; ledger S043/S044 and the S014 follow-through record what remains to be earned.

Installed four grayscale figures in `manuscripts/volume-2/assets/12-chapter/` and `12-interlude/`: phase change/nucleation, proper-time paths, gravity/clocks and horizon cones. Repaired the three label collisions Fable reported. All four were rendered and inspected; numerical checks and twelve rendered display equations are retained. Updated only the two active-source manifest hashes. No source provenance files, publisher files or other manuscript units changed. The author's unrelated `work/VOLUME_CLOSING_MOVEMENTS.md` edit remains untouched and outside the commit. Full print-layout and bibliography migration remain separate work.
''';p.write_text(s)
assert H(repo/'work/VOLUME_CLOSING_MOVEMENTS.md')==guards['unrelated_edit_sha256']
print('Installed rung 12, figures, adoption record, ledger and journal; active hashes updated.')
