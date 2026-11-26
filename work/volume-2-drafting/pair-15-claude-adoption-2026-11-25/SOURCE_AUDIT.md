# Rung 15 source and mechanism audit

25 November 2026. This is a claim-focused audit, not a claim to have reread every cited book or reviewed the father's medical record. Sources below are original papers, standards, institutional publications or the literary text. Links are also placed in the relevant manuscript notes. Existing general book references are retained where their attribution is appropriate; precise page/edition checking of those books remains a print-stage task.

## Chapter

| Claim | Evidence and disposition |
|---|---|
| Shannon epigraph | Northeastern-hosted transcript of *Creative Thinking*, 20 March 1952, contains the quoted passage. Ellipsis correctly removes “of one sort or another”; ending is an excerpt. Source note resolved. |
| Observability and channel capacity | Kálmán's 1960 works identify the state/model/known-input setting. Shannon's 1949 paper supports sampling and Gaussian channel treatment. Text now specifies the channel model; formal observability is not asserted to have been demonstrated for one patient. |
| Meadows | Information flows rank high, not first. Meter anecdote retained as Meadows's account from *Thinking in Systems*, not treated as a newly checked randomized trial. Her own *Leverage Points* essay linked. |
| Inattention, safety reporting, workarounds | Simons/Chabris original paper; Edmondson 1996 and 1999; Tucker/Edmondson 2003 original nine-hospital study. More reported errors need not mean more actual errors. First-order repair and illusory equilibrium support Alice's starting point, not a novelty claim for the stronger ratchet. |
| Tempe | NTSB HAR-19/03: detection 5.6 seconds before impact; changed classifications and discarded histories; imminent-collision determination at 1.2 seconds; one-second action suppression in the hard-braking case, then gentle braking/alert when collision could not be avoided within its configured limit. Repaired the claim that autonomous hard braking was simply unavailable in all circumstances. |
| Carroll | Gutenberg full text returned 503; checked public-domain 1866 text in Wikisource VIII–IX. Flower-pot, soldiers' evasion, all players except three in custody, low-voiced pardon, Gryphon's grammar all agree. XII's pack-of-cards ending remains. |
| Body | Cross-checked against adopted Interlude Δ and its physiology references, especially Rorsman/Ashcroft. Added mmol/L to the glucose value and retained hypokalemia as a possible contributor, not an established full cause. No records-level audit, venous-pressure reconstruction or ammonia inference was performed. The optional case study stays optional. |
| Beer, HROs, Dörner, Scott, Vaughan, Kahneman, signal detection | General book-level treatments retained. HRO resilience is present. The bounded-detection argument is standard, not a new finding. No invented source quotation or exact unpublished patient datum added. |

## Interlude

| Claim | Evidence and disposition |
|---|---|
| Quantum measurement | Distinguished observable-relative superposition, ideal repeatable measurement, back-action and interpretation. Not every measurement preserves an eigenstate; an arbitrary unknown state cannot be cloned. Selected records, not entire states/holons, are broadcast. These repairs match I14. |
| LIGO | Tse 2019, Yu 2020 (*Nature* 583:43–47), Ganapathy 2023 (*PRX* 13:041021). Sequence retained: high-frequency shot-noise benefit, below-SQL band, frequency-dependent broadband benefit. Displacement shorthand no longer implies one frequency-independent sensitivity. |
| Darwinism and weak measurement | Unden 2019 accepted manuscript/full paper and Kocsis 2011 experiment checked. Redundancy does not solve outcome selection; reconstructed average photon trajectories are not individually observed paths. |
| Quantum sensing | Degen/Reinhard/Cappellaro review. NV defect corrected to nitrogen plus adjacent vacancy. Sensors' performance depends on configuration/bandwidth; the chapter's short survey does not establish universal instrument specifications. |
| Metrology | JCGM 100:2008 checked. Uncertainty is not always a confidence interval. Calibration is a comparison, not automatically adjustment. BIPM 2024 optical-second roadmap is conditional 2030-or-later work, not an imminent adopted redefinition. |
| Vaccine cabinet | CDC's 2024 storage guidance and Pink Book distinguish refrigerated products from all vaccines, air from buffered stock-proxy readings, and excursion from established damage. Control probe and monitoring probe are separate. No source claims the invented installation exists or the figure traces were observed. No post-freeze European incident is imported. |
| Sensor physiology | Sjoding 2020 original study established a race-coded disparity, not every causal/calibration step. Sinha et al. 2017 gives device- and host-dependent CGM lag. Photodiode electron–hole generation, relative strain, and variable strip enzymes repaired locally. |
| Sampling, noise and controls | Exact 5 kHz/4 kHz alias identity checked numerically. Quantization doubles levels, not analog range. Deterministic interference can be filtered. Butterworth flat-passband property checked against manufacturer tutorial. Hysteresis illustration not a vaccine prescription; PID feedback sign shown explicitly. RTOS does not prove schedulability; Linux is not categorically excluded from control. |
| Noise experiments | Original crayfish (Douglass et al. 1993) and insole (Priplata et al. 2003) records checked. Benzi 1981, Srivastava 2014 retained. These different mechanisms do not prove Bob's universal band. |
| Networks and protocols | OASIS MQTT 5.0; Thread 2022 border-router paper; Matter 1.1 specification. QoS 2 is sender/receiver delivery, not physical actuation; Will detects lost connection and may be delayed. Sleepy endpoints do not route, while routers are usually—not definitionally—mains powered. Zigbee restored as a compact callback. Desired/reported/measured are semantic distinctions, not a compulsory vendor schema. |
| Battery example | Ideal average ≈9.22 µA and ≈23,855 hours from 220 mAh. Added real-cell losses and pulse limitations. Sampling/reporting/cadence are illustrative, not measured hardware figures. |
| Edge learning | Lin et al. NeurIPS 2022: 256 KB SRAM/1 MB flash, pretrained CNN sparse updates and compile-time preparation. Yang et al. CVPRW 2024: cache/reuse on real edge hardware including Jetson Orin NX. Learning is local and data-dependent; compilation does not do the learning in advance, and fine-tuning does teach something new. |
| IoT scale/security/history | 18.8 billion is IoT Analytics' 2024 projection. USENIX Mirai paper and NIST SP 800-82r3 checked. Zetter's Stuxnet account retained. Quayside withdrawal source explicitly cites COVID-era economics, so criticism is not made the sole established cause. |
| Bob's foundations | Dwork et al. 2006 original result protects bounded changes in released distributions, not absolute anonymity. Trapped-ion transport demonstration PRX 8:011038 supports the qualified noise-assisted example. Penney 2016 concerns behavioral response to surveillance; it does not validate a single law joining all scales. |

## Scope and outstanding work

- Book sources such as Beer, Dörner, Scott, Vaughan, Green/Swets, Fechner and Minorsky are established bibliographic anchors; full edition/page verification was not repeated. No precise new quotations from them were introduced.
- FreeRTOS's dynamic documentation page yielded no readable text to the web tool. The scheduling correction is a technical review of the claim, supported by the distinction between scheduler behavior and application deadline analysis; it is not presented as a fetched verbatim guarantee.
- The source-note comments that say “verify before print” remain because the author's merge rule protects comments. Individual resolved footnotes have had their “from memory” placeholders replaced. This audit records what was actually resolved.
- The quantum/patient/social interpretations remain visible proposals. S049–S050 record open tests. There has been no comprehensive originality search, no real pharmacy experiment and no new patient-record case study.
- Final print flow, accessibility within the publisher's final output, bibliography migration and author personalization remain outside this merge.
