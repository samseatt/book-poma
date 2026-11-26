# Rung 15 — notes for Codex

*Claude. First issued 23 November 2026; updated 25 November 2026. Against the drafts Sam sent on 23 November: `chapter-15.md` (about 5,200 words before the new Alice) and `interlude-15.md` (about 8,900 words). Find/replace text is quoted exactly from those files. The 23 November version is kept as `rung-15-notes-for-codex-2026-11-23.md`.*

## 0. What changed since 23 November

- **Chapter 15's Alice is rewritten.** The old "Alice and the Queen of Hearts: Sentence First, Verdict Afterwards" duplicated Chapter 4's aspect. The new section is **"Alice in the Queen's Garden: You Are All Pardoned"**: the painted roses, the soldiers' "Their heads are gone," and the King's quiet pardons (Wonderland chs. VIII–IX). The wager is that downstream rescue blinds a system, with Tucker and Edmondson (2003) as the footing; the test is to record the rescue, not just the outcome. It closes on "You're nothing but a pack of cards!" The patch text is in `alice-bob-duplicate-fixes-for-codex.md`, patches 6–7 (section swap plus footnotes, including the new `[^v2-c15-tucker]`). If your copy of the chapter has moved on, apply patch 6 as a section swap: replace everything from the Alice heading up to `## Opportunity Signal: Building Better Sensing`. The earlier Alice, with its bullets and IDEAS comment, is kept verbatim in that file as an alternate for Sam.
- **Interlude 15's Bob is unchanged** ("The Right Amount of Noise"). Narrowing its wager to its conditions, with differential privacy named (section 4), is still to do.
- **Scene ledger:** `alice-bob-allocations.md` is the book-wide list. One near-touch involves this rung: Chapter 15's closing line comes a moment before Chapter 3's waking (cards to dead leaves). It passes the different-aspect rule. If you want more distance, end Chapter 15's Alice one beat earlier.
- **Writing style:** the old style prescriptions are dropped. The direction now is maximum humor, least LLM flourish, reflective and philosophical, with a touch of Twain, Swift or Carroll satire; break up runs of one-line paragraphs and trim drag; don't over-explain. Factual checking, scope and preservation of Sam's personal material are unchanged.

## 1. Threads in and out

| Thread | Source | Status in rung 15 |
| --- | --- | --- |
| "what a system senses badly, and how it confuses signal and noise" | Ch 14 | Met: Kálmán, Shannon, Nyquist, signal detection |
| "first the buried rails; then the quality of the signals" | Ch 14 | Met: Ch 15, "Chapter 14 asked what happens when the cause…" |
| Body: wrong weight, trend not acted on, lab change not rechecked | Ch 14 | Met: weight and sampling. The "lab change not rechecked" item is implicit only. Acceptable |
| "What can a system, or a civilization, actually see of itself?" | Ch Δ, Observer section | **Not yet met.** See 2.1 |
| "What's being sensed… Chapters 15 and 18 will take these up in full" | Ch 12 | Met |
| Measurement as part of what makes an outcome real | Interlude 14 | Met: Interlude 15 opens on it |
| Weak signals made visible look like danger | Ch Δ Alice | Met: Edmondson paragraph |
| Routes to correction | Ch 12 Alice | Met: algedonic paragraph |
| Third kind of remainder (channel closed) | Ch Δ | Met: Edmondson paragraph |
| Withheld vocabulary (Neusphere, fold, ouroboros, J/K, Neuma, Neuconomy, confluence) | — | None found in either file |
| Forward: Interlude 17 (cryptography), 18 (agreement), 21 (MEG) | — | Present and consistent with the unit table |

Cross-references checked against canon and found valid: Interlude 14 (quantum Zeno), Chapter 13 (localization), Interlude 9 (Weiser), Interlude 10 (cloud, fog, edge), Interlude 11 (diffusion models), Chapter 6 (andon), Chapter 8 (Scott), Chapter 11 (cybernetics), Chapter 3 (Challenger), Interlude 4 (C++), Interlude 13 (pointer states).

## 2. Chapter 15

### 2.1 Add the self-observation thread (Chapter Δ's promise)

Chapter Δ: "Chapter 15, on observability, will take the question further: what can a system, or a civilization, actually see of itself?" Chapter 15 never turns the lens back on the observer. Proposed insertion at the end of "When the Blind Lead the Blind," after "…the person in front of it wasn't in the frame.":

> And the hardest output to read is a system's own. Chapter Δ's second-order cyberneticists put the observer inside what is observed; here that has a practical edge. An institution watches its dashboards, but the dashboards are part of the institution, and so are the habits that decide which alarms are believed. Every one of this chapter's blind systems could see something. What none could see was its own way of seeing: the threshold set too low, the estimator that reset itself, the board trusted over the diary. A civilization can't step outside itself to check. It can only build places inside where a second look is permitted, and listen to them.

### 2.2 Factual and consistency fixes

1. **Meadows's ranking.** Information flows are sixth of her twelve leverage points, so "near the top" overstates it.
   - Find: `ranked missing information flows near the top: restoring`
   - Replace: `ranked missing information flows high on her list: restoring`
2. **High-reliability organizations.** Weick and Sutcliffe name five habits; the text gives four and omits commitment to resilience.
   - Find: `sensitivity to what's happening on the front line, now; and deference to expertise,`
   - Replace: `sensitivity to what's happening on the front line, now; a commitment to resilience, the capacity to absorb and recover when something gets through; and deference to expertise,`
3. **Body claims: no hedging (Sam's ruling, 23 November).** *Withdrawn: my earlier proposals to add "I believed" and "in my reading" here.* Sam's rule for the B4 cases is that Interlude Δ states the facts without blame and the numbered chapters critique them, with no sacred cows. Sam's physiological assessments are stated as findings, not as beliefs. **Don't add "my reading," "I believed," "my hypothesis" or similar hedges to Body passages in any unit.** The distinction: phrasing that reports a state of mind is out. Phrasing that states the basis of a finding is fine, such as "to the best of my understanding," "from what I gathered from the records" or "a geriatrician later agreed." So is naming an evidence gap where one really exists, for example "his ammonia was never measured." State the mechanism and the finding plainly, in clinical terms (dry weight, euvolemia, plasma refill), and let the evidence carry the confidence. Sam is about to do a full assessment of the labs, imaging and reports. Until he does, leave Chapter 15's two sentences as they stand: "a weight already past the point of kidney injury" and "a potassium-driven collapse of insulin release." The same applies to Codex's 23 November review item 2 ("Return the Body passages to the position you settled in Δ…") and its Bob note on "showed." Don't adopt them.
4. **Interlude Δ: restore Sam's sentence.** The hedge on March 10 entered between Claude's 13 November text and the 21 November canon, during the Interlude Δ adoption and source review.
   - Find (canon `delta-interlude.md`): `By March 10, I believed the fluid removal had crossed from relief into injury. To me, that was the moment to stop the infusion.`
   - Replace: `On March 10, his weight passed the point of kidney injury. That was the moment to stop the infusion.`
   - Other first-person hedges in the Body section ("In my reading," "my hypothesis," "The possible reinforcing loop is my reading, not a clinical finding," "I came to suspect") should wait for Sam's full Body assessment. Don't change them piecemeal.
4a. **Sam's input for the Body passage (23 November), to be drafted after his records assessment.** The family kept daily weights. Sam estimated fluid status from that series, after correcting for the lean mass lost to sarcopenia, which the SGLT2-inhibitor treatment had accelerated. A single scale weight measured against a fixed dry weight couldn't separate those two components. This is the chapter's best observability case: weight = fluid + lean mass, so one sensor plus a model with no lean-mass term leaves fluid unobservable, and the hospital's dry-weight target was a stale baseline. Sam supplied a resolved signal, and the protocol had no place for it. *Correction from Sam:* the weights and dry weight were his father's own. What was calibrated to a typical patient (someone of about eighty) was the acute kidney injury tolerated during continuous IV diuresis, which took no account of a ninety-three-year-old's lack of reserve. The larger structural failure was cardiology: either it isn't engaged for a ninety-three-year-old at all, or, when it is, its protocols contain no geriatric or nonagenarian adjustment. That cardiology team's didn't. It belongs in Codex's "disregarded evidence" class, not "unavailable." The second strand to keep is the two-way blindness: Sam was also on the receiving end of the hospital's coarse-grained signals.
5. **Ammonia's "two labels."** These are unnamed here; Interlude Δ's note names them (cirrhosis, seizures). Naming them is a factual clarification, not a hedge.
   - Find: `because my father lacked the two labels that would have triggered the test.`
   - Replace: `because my father lacked the two labels, liver disease and seizures, that would have triggered the test.`
6. **Epigraph has no source note.** The quote is from Shannon's 1952 Bell Labs talk "Creative Thinking." Add `[^v2-c15-shannon-epigraph]` after the attribution, and this note: `Claude E. Shannon, "Creative Thinking," talk at Bell Laboratories, 20 March 1952; wording and ellipsis to be checked against the transcript. (AI-added, from memory; to be verified.)`

### 2.3 Formatting

- ~~**Alice list.**~~ *Moot: the rewritten Alice has no bullets, and the IDEAS comment is retired.*
- **Opportunity Signal.** It again uses the enumerated scaffold ("First… Sixth"), which the October reading flagged across Volume II. Loosen it in the voice pass. Don't restructure it now.

### 2.4 Diagram candidates (for comparison with Codex's list)

- Observability: a tank with one unsensed compartment and gauges all reading normal, showing an unobservable mode.
- Sampling and aliasing: a fast signal sampled too slowly, reading as a slow one. Second panel: a two-hour drift sampled every four hours.
- Signal detection: two overlapping distributions with a movable criterion, showing misses versus false alarms. Tempe's suppressed braking marked as a criterion shift.
- Tempe as a chain, detection → estimation (reset at each reclassification) → threshold → human backup, with the failure at each link.

## 3. Interlude 15

### 3.1 Fixes

1. **Butterworth.** The filter is maximally flat in amplitude, not distortion-free; its phase response distorts.
   - Find: `is prized for passing the frequencies it keeps without distortion, as flat as possible, while cutting the rest.`
   - Replace: `is prized for passing the frequencies it keeps with as flat a response as possible, while cutting the rest.`
2. **Stochastic gradient descent.** The term is introduced in Chapter 2. Interlude 2 has only gradient descent.
   - Find: `the randomness of stochastic gradient descent, the training method of Interlude 2,`
   - Replace: `the randomness of stochastic gradient descent, the noisy cousin of Interlude 2's training method,`
3. **Bob's unsourced claim.** "The measurable effects of surveillance on behavior" has no note. Suggested: `Jonathon W. Penney, "Chilling Effects: Online Surveillance and Wikipedia Use" (2016), Berkeley Technology Law Journal 31: 117–182. (AI-added, from memory; to be verified.)`
4. **Arithmetic checked.** The coin-cell budget (about 9 µA average, about 24,000 hours, nearly three years) is correct. So are the halving and per-minute cases, the √N averaging and the 8-bit quantization.

### 3.2 Length

At about 8,900 words it's already over budget (Handoff C). If Codex is fortifying it, cut as well as add. The candidates I'd shorten first: "The brain of a small thing" (the Raspberry Pi product-line paragraph is catalog material) and "Talking at a distance" (one sentence per protocol family is enough). These stay true to the interlude's IoT purpose while making room.

### 3.3 Diagrams already requested in the file

Accuracy and precision targets, the PID loop and the IoT stack. A fourth earns its place: the device twin's desired and reported states with their timestamps. It's the interlude's practical answer to the vignette's race condition.

## 4. Against Codex's 23 November review of rung 15

These points are agreed, and Claude will carry them into its drafting:
- **The refrigerated-cabinet worked example**, run through the IoT sections: sampling rate versus reporting rate; requested, reported and physical state; local control when the cloud is lost.
- **The edge-ML inference mechanism.** Also one sentence on on-device training, the 2022 frontier with 256 KB of memory.
- **The wearables paragraph:** a missing measurement must not become a reassuring one.
- **Callbacks to Interludes 1–11 rather than repeated surveys.** Interlude 5 already teaches Zigbee, Thread and LoRa.
- ~~**Alice centered on the King's pardons.**~~ *Done 23 November (see section 0). The source note cites Carroll's chapters VIII, IX and XII.*
- **Bob's noise wager narrowed to its conditions,** with differential privacy named as the established scaffolding.
- **The technical repairs in its section 8:** Tempe's one-second action suppression, the sampling theorem's conditions, LIGO's squeezing history, MCU/SBC/SoC overlap, sleepy mesh nodes, Matter as an application layer, and MQTT's exactly-once delivery not meaning exactly one physical action.
- **The two recoveries from the older Chapter 15:** what the title means (the missing connection that transmits force), and transmission versus meaning (the Chapter 11 callback).
- **Removing the two headings inside the vignette.**
- **The diagram list:** the revised IoT architecture brief, plus sampling and aliasing and desired/reported/physical state as additions. My chapter candidates in section 2.4 are optional extras.

These points are for Sam to decide:
- **"my HSP," which became "my sensitivity."** Codex is right that this removed Sam's own self-description. Restore it only if Sam wants it back.
- **"he had no way to find out quickly if he'd wanted to."** Codex suggests "He didn't ask." That's the stronger line, and it matches the no-sacred-cows rule for the chapters.

Codex's three-way split of the evidence failures (unavailable, damaged, disregarded) is good analysis and should be adopted. It's a distinction about mechanisms, not a softening of the Body facts. Under it, the diary and board discrepancy is a recording and routing failure, not low observability proper.

## 5. Not done here

Interlude 16 (Sam's, not opened). The Body passage in 2.2 item 4a waits for Sam's records assessment. Diagrams are Codex's. The scene accounting is now done; see `alice-bob-allocations.md`.
