from pathlib import Path
import json,re,hashlib,subprocess,difflib
r=Path('/tmp/poma-i17-20261126');p=r/'manuscripts/volume-2/17-interlude.md';pkt=r/'work/volume-2-drafting/interlude-17-claude-adoption-2026-11-26';s=p.read_text();src=(pkt/'17-interlude.md').read_text();old=(pkt/'prior-canon-17-interlude.md').read_text()
notes=dict(re.findall(r'^\[\^([^\]]+)\]: (.*)$',s,re.M))
scopes={
'mhc':'Bibliographic edition checked against NLM and contemporary 2016 review; textbook not inspected cover to cover. Basic cell/immune distinction repaired; no new clinical claim.',
'shannon':'Original-paper metadata and standard theorem checked; key-entropy distinction explicitly repaired. No claim of a new cryptographic proof.',
'dh':'Author-hosted original paper and group-size distinction checked; toy arithmetic independently recomputed.',
'deputy':'Primary Hardy account read, including STAT/BILL and home-files license; exact purpose mismatch retained. DPoP and RAR RFCs checked for the existing mechanism.',
'diginotar':'Fox-IT primary investigation located; public-web CT checked against Chrome policy. Private fleet certificates distinguished.',
'tte':'Mandiant full relevant metric passage checked: patch-relative measure, 138 exploited flaws, 15 excluded outliers, five versus 47 days. Main-text inference repaired.',
'apple':'Apple 2025 notice and April 2025 tribunal record checked. No claim about final litigation outcome; later 2026 decisions not imported into frozen V2.',
'notpetya':'Greenberg original reported investigation checked for Ghana/domain-controller detail. Attributed reporting retained; no independent Maersk audit asserted.',
'aicampaign':'Anthropic primary report page checked for date, attempted targets, few successes and limitations; vendor estimates are not independent replication.',
'aivuln':'Google primary Big Sleep disclosure and DARPA results checked; avoid conflating synthetic challenge bugs with real defects; no competition count added.',
'policy':'AWS official policy examples checked for Publish/topic versus Subscribe/topicfilter. JSON parse and exact grant checked; no AWS deployment or security certification.',
'sel4':'Original milestone and project proof assumptions checked; C-level 2009 proof separated from later binary work and whole-system security.',
'crowdstrike':'Vendor RCA and Microsoft July 20 estimate checked. Not literally simultaneous; many, not all, machines required manual intervention.',
'xz':'Freund original disclosure read, including 0.299s versus 0.807s example, affected release tarballs and prerelease spread. Cultivated identity not asserted as a known single person.',
'slammer':'CAIDA journal account plus initial report checked; 8.5 ± 1 seconds applies to first minute.',
'zkp':'Original work bibliographic cross-check and original cave-paper source located; protocol reasoning and 2^-20 independently checked. No full new proof audit.',
'immobilizer':'Journal/institution abstract and bibliographic details checked; reduced theft not impossibility. Bob social extension remains conjectural.',
}
lines=['# Source and mechanism audit','', 'Checked 26 November 2026. This is an editorial evidence check, not a penetration test or a claim to have reproduced every cited research result. Sources support the bounded claims in the final notes. Publication cut-off for the narrated diagnosis remains 11 March 2026; current source pages may contain later navigation or updates, which are not part of the passage.','', 'The full before/after record is in `local-edits.json`, `source-note-replacements.json` and `claude-to-adopted.diff`. All source-note IDs were retained; one policy note was added.','', '| Note | Evidence and review scope | Supporting sources |','| --- | --- | --- |']
for key,n in notes.items():
 k=key.replace('v2-i17-','');urls=re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',n)
 scope=scopes.get(k,'Linked original paper, official specification, institutional or author source checked at the cited mechanism/bibliographic scope; no full experimental replication claimed. Source note records the relevant limits.')
 lines.append('| '+key+' | '+scope+' | '+'; '.join(f'[{a}]({u})' for a,u in urls)+' |')
lines+=['','## Material findings','', '- Information hiding is not the same as an enforced security boundary; some language-level private access really is enforced.','- AEAD does not defeat replay by itself. Signing a reading is end-to-end integrity, not end-to-end encryption. Hardware-held keys do not stop compromised software from misusing its own identity.','- The sample gateway must not receive broad publish rights that accidentally include its command topics. The JSON is one statement, deliberately not a complete deployment policy.','- Revocation, audit coverage, memory safety and formal verification have explicit scopes. A cached data key is not a new KMS call on every decryption.','- Constant-frequency wearable uploads do not inherently reveal sleep; variable traffic/gaps can leak clues. A zero-knowledge proof can establish a predicate of a false credential without proving a false mathematical statement. An average does not describe each contributor, but known inputs can expose the remainder.','- Source corrections to Mandiant, Apple, SolarWinds, xz and CrowdStrike preserve the failures while removing misleading universals or population counts.','- Bob remains an offered extension. Existing capability/proof-of-possession mechanisms are groundwork, not evidence that stolen data can be made generally valueless or that a society can bind authority without binding people.','', '## Access and inference limits','', 'Janeway’s ninth edition was checked bibliographically, not line by line; its broad membrane/recognition analogy was corrected without adding specialized physiological claims. Several classic works are accompanied by public standards or author-hosted accounts; this does not claim a complete rereading of every book or paper. Maersk’s Ghana detail rests on original reported interviews, and Anthropic’s campaign rests on its own investigation. Both are identified as such. No unresolved factual choice requires the author to stop this merge.']
(pkt/'source-audit.md').write_text('\n'.join(lines)+'\n')
# Compare personal word streams while ignoring paragraphing and mechanical punctuation.
def norm(x):return re.findall(r"[a-z0-9]+",x.lower())
vsrc=src[src.index('Maybe my father'):src.index('## The Wisdom')]
vold=old[old.index('Maybe my father'):old.index('## Secrecy as Structure')]
ops=[(tag,a,b,c,d) for tag,a,b,c,d in difflib.SequenceMatcher(None,norm(vold),norm(vsrc)).get_opcodes() if tag!='equal']
(pkt/'preservation.md').write_text('''# Preservation and allocation

The incoming opening is unchanged byte for byte from “Maybe my father…” through the shelter/cage closing before “The Wisdom of Walls.” Compared with prior canon, its words are the same apart from mechanical punctuation, casing and paragraph/line-break consolidation. The exact prior layout remains in `prior-canon-17-interlude.md`. A normalized-word comparison is recorded below. No new childhood dialogue or biographical fact is supplied by this merge.

The prior canonical body contains no additional first-person episode outside that opening. Its early explanatory/outline material is retained in the snapshot, not pasted alongside the mature return. Claude’s exact recovery document preserves the cut social/biological/security-theater detours. The retained border callback was checked against canonical Interlude Δ’s Ballot and Chapter 8; it introduces no new event.

All incoming HTML comments are preserved, including completed and superseded DIAGRAM requests; a DRAWN status and actual image follow each current request. The Mneme/Logos ending is unchanged. Bob’s title, opening wager and author-marked paragraphs are retained as supplied. The current allocation list requires no new Carroll scene here.

First-use bold terms match I15’s pedagogical practice. No blanket unbolding or new book-wide style rule was introduced. Sources are footnoted; the new JSON is one small reading specimen, not a tutorial or a production configuration. Rung 18 keeps agreement/truth and Interlude 20 keeps fuller agency machinery.

Normalized old/new vignette word differences: '''+json.dumps(ops)+'\n')
(pkt/'README.md').write_text('''# Interlude 17: final Claude return adopted

26 November 2026. Single-pass merge authorized by Sam after the corrective structure brief. This return follows that brief: short domain opening, then sustained cybersecurity/privacy machinery, its failures, and a fleet under hostile automation. No further drafting handoff was necessary.

## Result

- Canon: `manuscripts/volume-2/17-interlude.md`.
- Three grayscale figures: `protected-fleet.svg`, `lock-and-permission.svg`, `surviving-recovery.svg`, under the interlude’s canonical asset folder.
- One AWS IoT JSON permission statement; existing DH arithmetic preserved and typeset.
- Opening, ending, Bob wager and protected comments retained. Local technical/source repairs are explicit in the review records. First-use bold terms retained to match I15.
- S053 records the conjecture about stolen authority and legitimate portability; V2-028 records adoption. Only this unit’s active manifest hash changes.

## Packet contents

`17-interlude.md` and the two `rung-17-*` documents are exact incoming snapshots. `prior-canon-17-interlude.md` and `drafting-brief.md` preserve the baseline and brief. `source-hashes.json` fixes provenance. `17-interlude-adopted.md` is the reviewed result. The two diffs, `local-edits.json`, `source-note-replacements.json`, `source-audit.md` and `preservation.md` distinguish substantive repairs, formatting, references and preserved material. Figure generation and validation scripts accompany the checks; PNGs are visual-review copies, not manuscript assets.

## Validation scope

The validation record checks footnotes, local images, Pandoc parsing, manifest identity, preservation, DH arithmetic, the JSON statement and SVG bounds. Chrome previews were visually inspected and crowded labels adjusted. This is an editorial pass, not a deployment test of AWS, a certification of the illustrative pharmacy installation, or a full publication build. Source-access and reporting limits are stated in the audit rather than hidden behind a blanket “everything verified.”

No incoming file, unrelated manuscript, bibliography configuration or publishing system was edited. No external message or publication was sent.
''')
print('Preservation word diffs:',ops)
