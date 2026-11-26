from pathlib import Path
import re,json,difflib,hashlib,shutil,subprocess
root=Path('/tmp/poma-i17-20261126');repo=Path('/Users/samseatt/projects/book-poma');pkt=root/'work/volume-2-drafting/interlude-17-claude-adoption-2026-11-26';p=root/'manuscripts/volume-2/17-interlude.md';s=p.read_text();edits=json.loads((pkt/'local-edits.json').read_text())
def fix(a,b,why,kind='B'):
 global s
 assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b);edits.append(dict(kind=kind,before=a,after=b,reason=why))
fix('AES, chosen in 2001 through an open international competition,','AES, standardized in 2001 after an open international competition,','Rijndael selected in 2000; FIPS standardized 2001.','A')
fix('its numbers doubling every eight and a half seconds.', 'its numbers doubling about every eight and a half seconds in the first minute.', 'CAIDA estimate applies to early exponential interval.')
fix('Kenneth Murphy and Casey Weaver, *Janeway\'s Immunobiology* (9th ed., 2016),', "Kenneth Murphy and Casey Weaver, [*Janeway's Immunobiology*](https://www.ncbi.nlm.nih.gov/nlmcatalog/101674267) (9th ed., released 2016; cataloged 2017),",'NLM metadata gives 2017; contemporaneous review dates release to 2016.','Reference')
fix('The estimated doubling time describes the early exponential phase;', 'The authors\' [initial report](https://www.caida.org/catalog/papers/2003_sapphire/) gives 8.5 ± 1 seconds in the first minute. The estimated doubling time describes the early exponential phase;', 'Exact primary source for quoted doubling number.','Reference')
fix('A capability need not be a bearer string: object capabilities can be protected references, and rights can be further attenuated.', 'A capability need not be a bearer string: object capabilities can be protected references, and rights can be further attenuated. For standardized sender-constrained tokens, see [RFC 9449, DPoP](https://www.rfc-editor.org/info/rfc9449/) (2023); for structured permission details, [RFC 9396](https://www.rfc-editor.org/rfc/rfc9396.html) (2023). Neither proves an actor\'s intentions.', 'Primary grounding for claimed bindings and existing foothold of Bob.','Reference')
p.write_text(s);(pkt/'local-edits.json').write_text(json.dumps(edits,ensure_ascii=False,indent=2)+'\n')
# Working records and exact comparisons.
for a,b,n in [('prior-canon-17-interlude.md',p,'canon-to-adopted.diff'),('17-interlude.md',p,'claude-to-adopted.diff')]:
 (pkt/n).write_text(''.join(difflib.unified_diff((pkt/a).read_text().splitlines(True),b.read_text().splitlines(True),fromfile=a,tofile='17-interlude-adopted.md')))
shutil.copy2(p,pkt/'17-interlude-adopted.md')
for f in ['edit.py','notes.py','draw.py','finish.py']:shutil.copy2(root/f,pkt/f)
# Scope-specific shared file updates copied from clean guarded baseline.
for name in ['work/journal/volume-2.md','work/EDITORIAL_CONTEXT.md','work/SPECULATION_LEDGER.md','work/manuscript-manifest.json']:
 dest=root/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(repo/name,dest)
pj=root/'work/journal/volume-2.md';pj.write_text(pj.read_text()+'''

## V2-028 — Interlude 17 cybersecurity return adopted

**26 November 2026 — completed in one pass.** The three 13:27 Claude returns follow the full I17 brief. Canon now moves from the preserved Wee Willie Winkie opening and a short biological/software-boundary preparation into fleet threat modeling, cryptography, permissions/delegation, operational security, privacy, hostile automation, failure/recovery and Bob. This allocation is specific to I17. I18's agreement/truth and I20's agency development remain separate.

The [adoption packet](../volume-2-drafting/interlude-17-claude-adoption-2026-11-26/README.md) preserves exact inputs, prior canon, the brief, all local edits and source notes. No additional personal episode was found outside the old opening; incoming opening and ending are unchanged. The older vignette's line-breaking variants remain in the prior-canon snapshot. The border callback is supported by Interlude Δ's Ballot and Chapter 8. Cut detours remain in Claude's recovery file, not silently lost.

Corrected local mechanisms and source overclaims, notably AEAD/replay, signing versus end-to-end secrecy, topic-level grants, language privacy versus security, token revocation, memory-safety/proof scope, metadata inference and zero-knowledge input truth. Repaired Mandiant's five-day denominator/outlier claim and Apple ADP withdrawal scope; kept Anthropic as attributed vendor reporting. Three grayscale SVGs and a small AWS IoT publish-permission JSON statement make the architecture visible. First-use bold terms follow I15. No new Carroll scene is allocated to Bob. S053 records its speculative extension with portability/recovery/exit constraints.

Validation and access limits are recorded in the packet. The manuscript is adopted, not published; no incoming file, other manuscript or publisher configuration changed.
''')
pe=root/'work/EDITORIAL_CONTEXT.md';t=pe.read_text();old='This specific allocation does not make all V2 interludes technology-heavy. Drafting and canonical adoption remain pending.';new='This specific allocation does not make all V2 interludes technology-heavy. The revised return was adopted on 26 November in one pass; see V2-028 and the [adoption packet](volume-2-drafting/interlude-17-claude-adoption-2026-11-26/README.md). The original brief remains provenance. Three figures, source repairs and the permission JSON are now in canon; S053 records Bob.';assert t.count(old)==1;pe.write_text(t.replace(old,new))
pl=root/'work/SPECULATION_LEDGER.md';pl.write_text(pl.read_text()+'''

## S053 Nothing Worth Stealing: stolen authority without stolen agency

**Location:** Interlude 17, Bob, adopted 26 November 2026.

**Wager:** some valuable authority might depend on a renewable relationship with a legitimate holder, purpose and context, so copying its representation does not carry away its usable power. The larger proposal is to reduce theft's payoff while preserving the rightful holder's ability to recover, delegate, move providers, bequeath and leave. The title is a provocative direction, not an assertion that data, cars or credentials are already worthless to thieves.

**Established footholds:** object capabilities, scoped and attenuated grants, proof of possession and sender-constrained tokens (RFC 9449), detailed authorization (RFC 9396), passkeys, signatures and theft-reducing immobilizers. These are existing mechanisms, not discoveries claimed by Bob. Its suggested experiment first measures these footholds; success alone would not establish the larger social proposal or its novelty.

**Why speculative:** transferable evidence is not a renewable relationship, but systems still need evidence to verify relationships. A live compromised endpoint, coerced owner, colluding verifier or abused recovery channel can preserve the thief's power. Disclosed information retains value. Binding can become provider captivity, inherited exclusion or surveillance, transferring rather than eliminating the master key. The general coexistence of low theft payoff and high legitimate portability is not demonstrated here; no exhaustive novelty review has been performed.

**Test and possible defeat:** compare reusable credentials with narrowly scoped, expiring, context-checked grants under matched tasks and resources. Include live-endpoint compromise, replay, coercion, recovery abuse, verifier collusion and correlated service failure. Measure unauthorized consequences alongside legitimate access, delegation, migration and recovery cost. If gains merely move a master key, deny legitimate exit or make people route around the controls, the proposal loses. Simple improvements over passwords are evidence for the mechanisms, not proof of a civilization-wide result.
''')
pm=root/'work/manuscript-manifest.json';m=json.loads(pm.read_text());found=[]
def upd(o):
 if isinstance(o,dict):
  if o.get('unit_id')=='v2-17-interlude':o['active_source']['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();found.append(o)
  for v in o.values():upd(v)
 elif isinstance(o,list):
  for v in o:upd(v)
upd(m);assert len(found)==1;pm.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('Staged final manuscript, record packet, journal, context, ledger and one manifest hash.')
