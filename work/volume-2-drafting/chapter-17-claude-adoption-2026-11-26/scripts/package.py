from pathlib import Path
import re,json,hashlib,difflib,shutil
R=Path(__file__).resolve().parents[1];S=R.parents[2]
repo=Path('/Users/samseatt/projects/book-poma')
chapter=S/'manuscripts/volume-2/17-chapter.md'
s=chapter.read_text().replace('The intervention ran during October–December 2020.','The intervention ran during September–December 2020.')
chapter.write_text(s)
def write(p,t):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.strip()+'\n')
packet='volume-2-drafting/chapter-17-claude-adoption-2026-11-26'
write(R/'README.md', '''# Chapter 17 — final Claude adoption

26 November 2026. Adopted the four 11:56–11:57 Calgary return files, with local repairs and two grayscale figures. Incoming files remain untouched. This is the completed merge record, not another drafting request.

## Editorial outcome

- **“Cages at Every Scale” stands**, as Sam explicitly requested. It pauses to compare rungs. Most examples remain inside the arguments they illuminate. This does not establish a dedicated critique section for future chapters, a B4 quota or an obligation to accuse for its own sake.
- The scholarship vignette is unchanged from the incoming return. The father's stated observations, the hospital-gown line, anger, humor, ceremonial frame, Duchess wager and closing are retained. The earlier canon was compared in full; four short images/self-implications were recovered. See [preservation](PRESERVATION.md).
- The equations retain their work: posterior odds, two-part description length and a forecast-response fixed point. The new figures expose omitted evidence and self-produced confirmation; they do not pretend to be patient measurements or empirical simulations.
- Corrected the Rumsfeld occasion, pinned DICE outputs to model versions, separated allegations/estimates from enumerated findings, and distinguished a revisable model from one that only explains failures away. Scientific laws are not equated with convenient omissions, and a genuine revision need not always narrow its predictions.
- Added one compact pre-cutoff result from a seven-week X experiment. It supplies a mechanism for why removing a recommender need not undo relationships formed under it. It does not establish a societal fixed point. Authors, bibliographic context and limits remain in a footnote.
- The source pass found mixed replication evidence for motivated numeracy and later corrections to the Meta feed experiment. The text retains a bounded account of the latter's 2020 result; the source audit records the access limit on the correction notices. No correction is silently presented as fully read.

## Book connections

Δ's remainder becomes evidence left outside the score; C12's compression and C13's boundary become the model's terms of admission; C15's measurements and C16's loops explain how a model can manufacture its apparent fit. Interlude 11's grip on possibilities returns as the space a cage permits. The model/agency problem points to C22, while DICE's welfare choices leave the substantive value question to C18. The ending still hands the reader to Interlude 17's protective boundaries. No neighboring manuscript was rewritten.

## Carry-forward work

The [active post-March queue](../../handoffs/2026-11-26-volume-ii-post-march-carry-forward.md) preserves the two incoming decisions documents: Coda II's summer dashboard and Interlude Θ's Gate Zero aftermath. “Big Dig” and “Russian freezer” await Sam's identification. The optional detailed patient reconstruction belongs to later VitalEdge work; it is not silently performed or asserted here. Alice's testable but unestablished trajectory is S052 in the speculation ledger.

## Evidence and reproducibility

- [Source audit](SOURCE_AUDIT.md): claim-level checks and explicit limits.
- [Preservation](PRESERVATION.md): memoir, recovered lines, intentional omissions and exact snapshots.
- `inputs/`, `input-hashes.json`, `head.txt`: fixed incoming and former-canon provenance.
- `incoming-to-adopted.diff`, `prior-canon-to-adopted.diff`: complete comparisons.
- `local-edits.json`, `note-repairs.json`, `final-edits.json`: local changes; inherited Claude changes are visible in the larger diff.
- `scripts/`: preparation and figure construction; these are editorial provenance, not a build hook that should overwrite future author edits.
- `previews/`, `render-checks.json`, `figure-numerics.json`: grayscale render and numerical checks.
- `validation.json`, `manuscript-check.json`: final structural and preservation results.

No publication, external communication, full-book re-render or blanket C12–16 rewrite is part of this adoption.
''')
write(R/'PRESERVATION.md','''# What survived, and what was recovered

The incoming restored personal opening is retained byte for byte between the epigraph and “The Model Before the Cage.” It carries the back-bencher, mispronounced name, doppelgänger search, clothes, microphone and new self-model; these are not replaced with an editorial summary. The old canonical file is also preserved verbatim, so no author material is recoverable only from memory.

The father's daily weight trend, weakness, visible skeletal-muscle atrophy and falling albumin remain Sam's supplied observations. The merge does not use a clinical protocol to erase them or invent a chart review. Coding machinery is explained without claiming that its reimbursement consequences caused this patient's diagnoses. A separate records reconstruction remains optional future work.

Four concise recoveries from older canon:

1. “The system becomes exquisitely instrumented—and permanently confused.” At the measurement/dynamics hinge; the old sentence began “Otherwise.”
2. “The model is learned as posture.” At identity-based model lock-in; condensed from the prior proposition/posture passage.
3. “The cage is not made of darkness. It is made of orientation.” At the end of “Cages at Every Scale.”
4. “Even skepticism about models is itself a model of how systems behave.” In the Opportunity Signal, keeping the chapter implicated in its own diagnosis.

Kept the return's “ludic fallacy in a hospital gown,” C22 pointer, model-zero framing as an interpretation, sharper critique and developed Duchess wager. The final Opportunity Signal remains prose. The ending and incoming AI/DIAGRAM/OVERLAP comments are protected. New comments record fulfillment rather than deleting drawing requests.

Intentional compression remains intentional: no reinstatement of repetitive general cage explanations, generic lists of model virtues, or a separate four-case annex. Claude's return note records the passed-stone/pneumonia material already carried by C15, the rejected hypothetical human-driver rescue, and the removed three-oaths paragraph; they are preserved in provenance, not silently reintroduced. No childhood grade recollections are moved out of recovery into this chapter.

The prior canon's only pre-merge file history was its September 2026 import. The current merge adds no invented memoir and does not claim to identify authorship from prose alone. Full snapshots and the canonical diff are the recovery mechanism when authorship is mixed.
''')
# A complete note inventory distinguishes directly checked claims from retained books.
notes=dict(re.findall(r'^\[\^(v2-c17-[^]]+)\]:\s*(.*)$',s,re.M))
review={
'box':'Primary chapter, section 1.1/p.202; maxim retained.',
'korzybski':'Established book/essay attributions retained; no full-edition collation. Corrected the quoted phrase’s word-count claim.',
'ludic':'Established Taleb book attribution retained; application to trial reference classes is the chapter’s extension.',
'kuhn':'Established book attribution retained; a recurring account, not a universal mandatory sequence. The MDL reading is the author’s.',
'meadows':'Primary leverage-points essay; paradigm/change-of-paradigm ranking checked.',
'mackenzie':'Established book and primary option-pricing bibliographic references retained; added hedging to the trading mechanism, not a new claim that theory alone caused prices.',
'dorner':'Established book retained; no new quantitative inference or fresh full-book collation.',
'harari':'Established book references retained; no new quotation introduced.',
'cruise':'Company-commissioned Quinn Emanuel report, DOJ admission/DPA and GM announcement compared. Written omission, supplied video and funding decision distinguished; no conviction or unsupported shutdown causality asserted.',
'kahan':'Original study and preregistered replication checked. Added the mixed-replication limit; retained the mechanism as conditional.',
'festinger':'Primary book account checked for prior publicity; renewed recruitment after disconfirmation, not first-ever recruitment.',
'planck':'Primary AER paper: 452 deaths before retirement, not all sudden. Outside entry in these fields does not prove a universal law.',
'carroll':'Gutenberg edition and indexed chapter IX text checked. Mustard-as-mineral is Alice’s thought; threats of execution are not completed executions. Later kitchen/pig allocation stays with Θ.',
'craik':'Established Craik/Johnson-Laird bibliography retained; no full-book rereading claimed.',
'churchman':'Established Churchman/Ulrich bibliography retained; boundary critique is not treated as proof of every application.',
'simon':'Primary 1962 paper; near-decomposability is conditional, not a rule for all complex systems.',
'weight':'Posterior-odds identity checked algebraically. Sequential evidence must condition on what is already counted; no independence assumed by repetition alone.',
'cromwell':'Cambridge reproduction of the letter and the discrete-hypothesis distinction checked; continuous point zeros are not logical impossibilities.',
'mdl':'Original Rissanen reference and Grünwald account checked. Residual includes stochastic scatter. Institutional omitted-cost analogy is explicitly the book’s extension.',
'merton':'Original article: fictional Last National Bank; Cartwright Millingville is the president, not the city.',
'fixedpoint':'Original Simon paper explicitly builds on Grunberg–Modigliani. Conditions and limitations retained. Illustrative curve independently generated and checked.',
'popper':'Established chapter/quotation attribution retained; no new claim that stronger falsifiability alone establishes truth.',
'cmg':'CIHI definitions and reabstraction report checked. MRDx assigned from discharge chart; grouping and funding use vary. No patient-level causal finding inferred.',
'trials':'Published systematic-review references and exclusion findings checked; no claim that every treatment ceases to work above a birthday.',
'dxerror':'Primary BMJ paper: modeled annual 371k deaths and 424k permanent disabilities, not counted deaths or harm attributable only to model cages.',
'nseers':'Penn State/Rights Working Group report and CRS domestic call-in counts checked, distinct from all border registrations. No known resulting terrorism convictions, not a search of secret records.',
'iraq':'NATO June 6 2002 transcript, SSCI July 9 2004 report and WMD commission compared. Empty searches carry evidence according to sensitivity. Mortality estimate identified by scope and uncertainty.',
'articlev':'Lutz study and amendment dates checked; opposed interpretive criticisms attributed, not constitutional-law neutrality claimed.',
'amini':'UN fact-finding reports checked. Allegedly improper hijab is the enforcement allegation; custody death and crackdown retained.',
'churchabuse':'John Jay and Pennsylvania grand-jury reports distinguish allegations from convictions; reassignment/concealment documented. Replaced a dead report landing page with the court-hosted report.',
'ukraine':'RUSI primary investigation: planned ten-day campaign followed by occupation, not completed occupation of all Ukraine in ten days.',
'fcic':'FCIC primary report: 83% denominator is 2006 Moody’s Aaa mortgage tranches later downgraded, not all rated assets or all defaults.',
'fbfiles':'Released Meta decks and Senate documentation checked; denominator limited to girls already reporting body-image trouble. Internal findings are not a randomized causal estimate.',
'myanmar':'UN fact-finding report and company response checked; critical platform role retained without reducing the whole atrocity to one algorithm.',
'meta2023':'Original author record and primary 2022 computational paper checked. Narrow 2020 experimental result retained. Correction metadata confirmed; full correction notices inaccessible in this pass. See access note below.',
'perception':'Primary report: 55/30 pooled average over selected items, not identical party estimates. Association with news use is not a causal experiment.',
'sycophancy':'Original research and OpenAI’s April 2025 rollback account checked. Duchess interpretation extends beyond those experiments.',
'dsge':'Blanchard and Vines/Wills primary assessments checked; criticism limited to pre-crisis workhorse models with inadequate finance, not all macroeconomics.',
'dice':'Nordhaus Nobel lecture fig.5 DICE-2016R3 over 3°C in 2100; Barrage/Nordhaus DICE-2023 cost-benefit path 2.6°C in 2100. Version-specific optimization, not a controlled attribution to one changed assumption.',
'epigraph':'Public-domain Saunders translation checked against the page image/text; attribution supplied.',
'x2026':'Primary Nature paper, online 18 February 2026, checked. Platform/period-specific on/off asymmetry and continued followings; not a within-person reversal test or permanent fixed point.'}
assert set('v2-c17-'+k for k in review)==set(notes)
rows=[{'id':k,'review':review[k.removeprefix('v2-c17-')],'reference':v,'urls':re.findall(r'\]\((https?://[^)]+)\)',v)} for k,v in notes.items()]
write(R/'sources/source-audit.json',json.dumps(rows,ensure_ascii=False,indent=2))
table='\n'.join('| '+r['id']+' | '+r['review'].replace('|','\\|')+' |' for r in rows)
write(R/'SOURCE_AUDIT.md','''# Chapter 17 source and claim audit

26 November 2026. Checked the numerical, historical, medical-system, political and technical claims identified in the return; repaired the manuscript locally. This is not a new clinical case reconstruction or a claim to have reread every cited book. Author observations are retained as supplied. Linked source details are in the manuscript notes and [machine-readable inventory](sources/source-audit.json).

| Note | Check and disposition |
|---|---|
'''+table+'''

## Access and verification limits

Some publisher endpoints returned 403 or browser challenges; primary author-hosted copies, official reports and indexed primary text were used where available. Gutenberg's live endpoint also failed intermittently; its indexed chapter text supported the Carroll check. Older foundational books explicitly marked above have retained bibliography, not a false certificate of full-edition verification. Stable IDs are preserved.

The Guess et al. feed paper has [a 2024 correction](https://doi.org/10.1126/science.adu8261) and [a 19 March 2026 correction](https://doi.org/10.1126/science.aeh2575), confirmed through [PubMed](https://pubmed.ncbi.nlm.nih.gov/41855352/) and publisher indexing. Direct full notices could not be retrieved in this pass. Secondary summaries disagree about details, so they have not been used as scientific evidence or to manufacture a specific correction claim. The original, narrowly described 2020 attitudinal result is also described in the independently checked [February 2026 primary X study](https://doi.org/10.1038/s41586-026-10098-2). Nothing in the chapter relies on the corrected Instagram content-classification counts. Obtain the complete notices before the final reference pass; reconcile any material change rather than treating the March frame as permission to retain an error. The later correction is an editorial verification item, not an event to force into the story.

## Technical checks

Posterior odds require defined conditional probabilities; repeated observations are not independent automatically. MDL includes residual scatter; a bureaucratic refusal to score evidence is not a result of MDL. A fixed point requires an appropriate self-map and does not guarantee uniqueness, stability, discoverability or desirability. The figure's normalized curve is illustrative; its formula and computed crossing are saved separately. Alice's aging-model trajectory remains a wager (S052); the test now permits genuine revisions that broaden as well as narrow a model, and requires prospective exposure to failure.
''')
write(S/'work/handoffs/2026-11-26-volume-ii-post-march-carry-forward.md','''# Volume II carry-forward: the summer dashboard and Gate Zero

26 November 2026 · Active working queue for Sam, Claude and Codex

This incorporates Sam's decisions relayed in the 11:57 addendum and post-March list. Exact incoming copies are preserved in the [Chapter 17 packet](../volume-2-drafting/chapter-17-claude-adoption-2026-11-26/inputs/). It does not itself change Coda II or Interlude Θ.

## Placement

Volume II's numbered chapters/interludes retain the silent March 11, 2026 vantage. Earlier events and mechanisms still operating later may remain there. **Coda II** may look back over March 11–September 11 as the summer dashboard of diagnosis, including Sam's father's death. **Interlude Θ** may carry September 11 through the end of writing, approximately the end of 2026: what is starting to happen around Gate Zero, including its immediate aftermath. Launch remains September 11, 2026; Gate 1 remains the March 11, 2029 progress gate.

| Item | Destination / next action |
|---|---|
| Father's death | Coda II; Sam supplies the personal account. Do not invent scene details or date precision. |
| “Big Dig” | Sam to identify the intended event. Do not infer it from the older Boston example. |
| “The Russian freezer” | Sam to identify the incident and its date. Do not substitute a remembered refrigeration cyberattack. |
| Ukraine war | The 2022 failed campaign assumptions remain in C17. Later developments belong according to their dates and the mechanism they reveal. |
| Outages / other public events around Gate Zero | Interlude Θ after identification and source checks; this is a queue, not factual adoption. |
| Later source corrections | Editorial verification, regardless of narrative date. The March 19, 2026 correction to Guess et al. is logged in C17's source audit; obtain the full notice before print. Do not turn bibliography maintenance into a ceremonial event. |

Chapter 17 did not supply a post-March event to relocate. The added X study was published online February 18, 2026 and reports a 2023 experiment, so it fits the frame even though its journal issue appeared later.

## Standing editorial understanding

“Cages at Every Scale” is Sam's approved pause in C17. Future numbered chapters weave diagnosis into their argument; no recurring B4 section, case count or critique quota. Use V1's domains/upheavals and B4 when the current lens exposes something new. Interlude Δ keeps its explanatory job. Author observations are assessed case by case, not softened by a blanket rule or endorsed as a new records analysis. Preserve findings Sam supplies; flag a genuinely unresolved inference locally. The optional detailed father-case reconstruction remains later VitalEdge work, with possible consequences for Body when it is actually done.
''')
# Update the current handoff's front status; the dated revision request remains useful history.
h=Path('work/handoffs/2026-11-26-volume-ii-diagnostic-reconciliation-for-claude.md');t=(repo/h).read_text()
a='**The next drafting task is a focused revision of the current `claude/17-chapter.md`. Do not begin a blanket critique expansion of Chapters 12–16.**'
b='**Completed later on 26 November:** the Chapter 17 return is adopted into canon, including local accuracy repairs and two grayscale figures. Sam explicitly retains “Cages at Every Scale”; this does not establish a recurring critique section. See the [adoption packet](../volume-2-drafting/chapter-17-claude-adoption-2026-11-26/README.md) and [post-March working queue](2026-11-26-volume-ii-post-march-carry-forward.md). The focused revision request below is historical; the volume-wide guidance remains active. Do not begin a blanket critique expansion of Chapters 12–16.'
assert a in t;write(S/h,t.replace(a,b))
p=S/'work/EDITORIAL_CONTEXT.md';t=p.read_text()
a="Read [the current Claude handoff](handoffs/2026-11-26-volume-ii-diagnostic-reconciliation-for-claude.md) and B-071 before continuing. Reviewed canon now includes V1 through rung 11 and V2 Δ, rungs 12–15 and Chapter 16. Interlude 16 remains Sam's separate work. Chapter 17's expanded Claude return is reviewed for direction and selected substantive problems, not yet adopted. The next drafting task is its focused integration/repair, not a blanket expansion of C12–16."
b="Read [the current Claude handoff](handoffs/2026-11-26-volume-ii-diagnostic-reconciliation-for-claude.md), B-071 and B-072 before continuing. Reviewed canon now includes V1 through rung 11 and V2 Δ, rungs 12–15 and Chapters 16–17. Interlude 16 remains Sam's separate work. Chapter 17's return is adopted with its restored vignette, developed Duchess, local accuracy repairs and two figures. Sam retains ‘Cages at Every Scale’ as a deliberate pause; future critique belongs within the argument, with no recurring section or quota. The [post-March queue](handoffs/2026-11-26-volume-ii-post-march-carry-forward.md) carries the latest Coda II / Interlude Θ placement decisions."
assert a in t;t=t.replace(a,b).replace("The focused audit does not certify all references anew or complete C17's eventual source/recovery/figure work. See V2-025 for the exact scope.","The earlier focused audit is recorded in V2-025; C17's completed source/recovery/figure pass and its verification limits are in V2-026 and the adoption packet.")
write(p,t)
def append(p,t):p.write_text(p.read_text().rstrip()+'\n\n'+t.strip()+'\n')
append(S/'work/journal/book.md','''## B-072 — C17 adopted; cross-rung pause and post-March placement

**26 November 2026 — single-pass Chapter 17 adoption completed.** Sam explicitly retains “Cages at Every Scale” as a useful pit stop. This exception does not authorize recurring critique/B4 sections, quotas or accusation for its own sake in later chapters. Reuse V1 and B4 where the current systems lens reveals a different failure. B-071 remains active; the C17-pending status there is superseded by this entry.

The four 11:56–11:57 Claude returns are preserved in the [adoption packet](../volume-2-drafting/chapter-17-claude-adoption-2026-11-26/README.md). Canonical C17 retains the incoming personal opening, supplied father observations, humor, developed Duchess wager and ending; four concise canonical images/self-implications return. Two grayscale figures are drawn and checked. Local source/technical repairs preserve the indictment and separate evidence from interpretation. S052 records Alice's wager. V2-026 records validation and source-access limits.

The [active carry-forward queue](../handoffs/2026-11-26-volume-ii-post-march-carry-forward.md) preserves the latest chronology: Coda II may use the March–September 2026 summer dashboard, including the father's death; Interlude Θ may carry Gate Zero through the end of writing. “Big Dig” and “Russian freezer” remain unidentified leads, not adopted events. Patient observations are assessed on their evidence case by case; an optional future clinical reconstruction is not manufactured or made a condition of this merge. No other manuscript, incoming draft or publisher configuration changed.
''')
append(S/'work/journal/volume-2.md','''## V2-026 — Chapter 17 final return adopted

**26 November 2026 — completed, superseding C17's pending status in V2-025.** Adopted `claude/17-chapter.md` and read the contemporaneous return note, post-March queue and addendum. Full incoming and prior-canon snapshots, hashes, local edits, source audit and comparisons are in the [packet](../volume-2-drafting/chapter-17-claude-adoption-2026-11-26/README.md).

Kept “Cages at Every Scale” by explicit author direction; the B4 and public examples otherwise remain inside the relevant argument. The scholarship vignette is unchanged from the restored return. Kept Sam's listed physiological observations without an invented record review. Restored the instrumentation/confusion, learned posture, orientation and self-implicating skepticism lines from prior canon. The existing closing and comments remain.

Repaired the Rumsfeld occasion and source date; pinned DICE to explicit versions; checked coding/trial exclusions, modeled diagnostic-harm estimates, Cruise admission/video/funding distinctions, NSEERS denominators, RUSI chronology, Moody's tranche denominator, internal Meta evidence and the perception-gap averaging. Added motivated-numeracy replication limits. Kept MDL's charge for scatter and the distinction between a true law's constraint and a model's convenience. Alice's test now allows genuine broadened revisions and prospective failure. A brief February 2026 primary X experiment adds the persistence of algorithm-induced followings. No new section or broad redraft added.

Figures 17.1 and 17.2 are grayscale SVGs with readable labels and accessible descriptions. The first contrasts a complete description with an institution's omitted evidence; the second illustrates a forecast-response fixed point. Original DIAGRAM requests remain with fulfillment comments. Native footnotes, equation parsing, image links, active-source hash, protected opening/ending/comments and figure arithmetic are validated in the packet; only this unit's manifest hash is refreshed.

Scope limits: retained foundational books are identified as bibliography rather than falsely certified full rereads. Full 2024/2026 Meta correction notices were inaccessible; metadata and the narrowly used result are documented, with a final-reference follow-up. No patient-specific causal reconstruction, publication or neighboring-chapter rewrite occurred. The latest addendum/Todo now have an actionable local home; B-072 and the updated handoff supersede pending drafting instructions.
''')
append(S/'work/SPECULATION_LEDGER.md','''## S052 The Duchess: a cage that survives by agreeing

**Location:** Chapter 17, Alice and the Duchess, adopted 26 November 2026.

**Wager:** some long-lived model-cages move from brittle prohibitions to accommodating almost any result while becoming less hospitable to independent challengers. Their claims soften while the power to challenge them remains bounded. The line about models aging from walls into embraces is an offered trajectory, not a universal empirical law. The scholarship image and the Duchess are explanatory images, not its proof.

**Established footholds:** confirmation and motivated reasoning, post-hoc accommodation, self-fulfilling expectations, institutional selection and measured model sycophancy. None establishes this specific age trajectory across institutions; some numeracy findings have mixed replication. Models can legitimately broaden, learn exceptions and change their questions.

**Why speculative:** age, survivorship, discipline, selection and already-declining performance could produce the appearance. There is no established general measure here of how much a model says or how much dissent it allows. Institutional speech, actual predictions and coercive machinery can diverge. Flexible agreement may be learning, rhetoric or capture. Novelty has not been established by exhaustive review.

**Possible test:** sample young and old models in comparable settings; independently code post-failure revision/accommodation and the treatment of challengers. Score predictions on later evidence, with evidence opportunities and resources considered. A genuine revision changes risky commitments; it need not always rule out more worlds. Compare surviving and failed institutions, control prior performance, and look for counterexamples. If older models sustain discriminating predictions and independent challengers, or the pattern is confined to prior failure, the broad wager loses. Do not make a test that diagnoses every disagreement with it as another cage.
''')
# Refresh only the affected unit's digest; preserve manifest formatting elsewhere.
p=S/'work/manuscript-manifest.json';t=p.read_text();old=json.loads((R/'input-hashes.json').read_text())[-1]['sha256'];new=hashlib.sha256(chapter.read_bytes()).hexdigest()
assert t.count(old)==1;t=t.replace(old,new);p.write_text(t)
write(R/'proposed/17-chapter.md',s)
for name,original in [('incoming-to-adopted.diff','17-chapter.md'),('prior-canon-to-adopted.diff','prior-canon-17-chapter.md')]:
 a=(R/'inputs'/original).read_text();(R/name).write_text(''.join(difflib.unified_diff(a.splitlines(True),s.splitlines(True),fromfile=original,tofile='adopted/17-chapter.md')))
print('Packet, carry-forward queue, context, journals, ledger and manifest prepared.')
