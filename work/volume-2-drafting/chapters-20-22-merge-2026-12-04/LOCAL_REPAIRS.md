# Local repairs after Claude’s return

Exact local changes; source/precision fixes retain the accepted conjectures. No private incident has been invented.

## Chapter 20

### 1. Canonical shared-media path

**Before**

(assets/shared/chapter-arrow.png)

**After**

(../assets/shared/chapter-arrow.png)

### 2. QUIC is not the newest protocol; not all header information is encrypted

**Before**

the newest transport protocol travels inside UDP and encrypts its own headers, so the network can't fossilize it too

**After**

QUIC travels inside UDP and protects much of its transport information from inspection, to make it harder for the network to fossilize it too

### 3. Remove misleading atom-count/feature-size equivalence; preserve physical mechanism

**Before**

That bargain broke in the mid-2000s, when leakage stopped shrinking along with the transistors and clock speeds stalled; since then the industry has added cores, accelerators and ever more elaborate packaging instead. A silicon atom is about a fifth of a nanometer across. Today's "three-nanometer" chips are named by marketing rather than by ruler, but their finest features are still counted in a few dozen atoms, close enough to the floor that electrons begin tunneling where they aren't wanted.

**After**

That bargain broke in the mid-2000s, when voltage stopped falling in step with size and power and leakage constrained further gains in clock speed; since then the industry has added cores, accelerators and ever more elaborate packaging. Today's "three-nanometer" chips are named by marketing rather than by ruler, but the physical trouble is real: shrinking a barrier far enough lets electrons tunnel through it where they aren't wanted.

### 4. Bandwidth limitation depends on inference stage, batch and hardware

**Before**

Meanwhile, generating each word of a large model's answer means hauling much of the model from memory to the arithmetic, so the newest AI chips are judged as much by their memory bandwidth as by their arithmetic.

**After**

Meanwhile, generating a large model's answer a token at a time, especially in small batches, can cost more in moving weights from memory than in arithmetic. AI chips are judged by their memory bandwidth as well as their calculating power.

### 5. Investigators documented integration rationale, not a universal impossibility

**Before**

and the two couldn't run together. Investigators found that their radars shared frequencies, and that the vehicle had no design for deciding whose braking command won if both asked at once.

**After**

and its developers treated simultaneous operation as incompatible. Their radars shared frequencies, creating a risk of interference, and the vehicle had no design for deciding whose braking command won if both asked at once.

### 6. The final NTSB report does discuss simulations and the loss of safety redundancy; avoid claiming no evidence or proven superiority

**Before**

Whether it would have changed that night, the report doesn't say, and neither will I. The architectural point stands without it: a better part arrived

**After**

That doesn't settle what would have happened that night. The architectural point stands without it: an additional system arrived

### 7. City planners do exist; assign the incentive to the actor under examination

**Before**

the one thing nobody is paid to change

**After**

the one thing the carmaker isn't commissioned to change

### 8. Correlated common dependency, not necessarily one physical single point

**Before**

Concentration turns these dependencies into single points of failure.

**After**

Concentration lets one faulty change travel across thousands of otherwise separate systems.

### 9. Local control was not universally disabled

**Before**

Hubs that relied on the cloud stopped working, and owners were advised not to factory-reset anything, because setting a device up again required servers that no longer existed.

**After**

Cloud-dependent app and remote control stopped working, though some local links survived, and owners were advised not to factory-reset anything: setup could need the very servers that had disappeared.

### 10. Do not invent account loss as the cause of the author's lost photographs

**Before**

My photographs needed an account; these light switches needed a company.

**After**

A photograph may need an account; these light switches needed a company.

### 11. State intervention rather than erasure of transaction history; avoid universal community agreement

**Before**

The Ethereum community undid the theft by forking the blockchain, and the dissenters carried on with the original chain under a new name.

**After**

Most of the Ethereum network adopted a fork that moved the affected funds into a recovery contract, while dissenters carried on with the unforked chain as Ethereum Classic.

### 12. Source verification / bibliographic repair

**Before**

[^v2-c20-cobol]: "COBOL-coding volunteers sought as slammed mainframes slow New Jersey's coronavirus response," *The Register*, 5 April 2020, quoting Governor Phil Murphy's briefing of 4 April 2020 ("systems that are 40-plus years old"); [link](https://www.theregister.com/2020/04/05/new_jersey_seeks_cobol_volunteers/). See also NPR, "'COBOL Cowboys' Aim To Rescue Sluggish State Unemployment Systems," 22 April 2020.

**After**

[^v2-c20-cobol]: Governor Phil Murphy, [New Jersey briefing transcript, 4 April 2020](https://nj.gov/governor/news/news/562020/approved/20200404b.shtml), requesting COBOL volunteers for systems he described as forty-plus years old; [state-library archive](https://dspace.njstatelib.org/server/api/core/bitstreams/23450789-1090-4acb-92c3-03a2f11afb99/content).

### 13. Source verification / bibliographic repair

**Before**

[^v2-c20-ipv6]: IPv6 was first specified in RFC 2460 (1998), now RFC 8200 (2017). Google's measurement first showed more than half of its users reaching it over native IPv6 on 28 March 2026 (50.10%): Internet Society Pulse, ["18 Years Later, IPv6 Reaches Majority"](https://pulse.internetsociety.org/blog/18-years-later-ipv6-reaches-majority); [Google IPv6 statistics](https://www.google.com/intl/en/ipv6/statistics.html). Other measurements (APNIC, Cloudflare) put adoption lower, around 40 to 43 percent.

**After**

[^v2-c20-ipv6]: IPv6 was first specified in [RFC 1883](https://www.rfc-editor.org/info/rfc1883/) (December 1995), revised in RFC 2460 (1998), and standardized in its current form in RFC 8200 (2017). Google's series first crossed 50% in March 2026: [Google IPv6 statistics](https://www.google.com/intl/en/ipv6/statistics.html) and APNIC's contemporary analysis, ["Google hits 50% IPv6"](https://blog.apnic.net/2026/04/28/google-hits-50-ipv6/). This measures users reaching Google, not all internet traffic, and the share fluctuates.

### 14. Source verification / bibliographic repair

**Before**

[^v2-c20-quic]: QUIC, RFC 9000 (2021), runs over UDP and encrypts most of its transport header partly to resist ossification by middleboxes; on the general problem, Brian Trammell and Mirja Kühlewind, RFC 8546, "The Wire Image of a Network Protocol" (2019). To verify the exact RFC wording before print.

**After**

[^v2-c20-quic]: [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) (2021) specifies QUIC over UDP; parts of its header remain visible. [RFC 9065, "Considerations around Transport Header Confidentiality, Network Operations, and the Evolution of Internet Transport Protocols"](https://www.rfc-editor.org/info/rfc9065/) (2021), explains how protecting transport information can resist ossification. See also RFC 8546, "The Wire Image of a Network Protocol" (2019).

### 15. Maximum signed value and overflow instant differ by one second

**Before**

overflow at 03:14:07 UTC

**After**

reach their maximum at 03:14:07 UTC and overflow one second later

### 16. Source verification / bibliographic repair

**Before**

[^v2-c20-leftpad]: The npm "left-pad" incident of March 2016; npm's own account, "kik, left-pad, and npm" (npm blog, 2016). To verify the line count and dates before print.

**After**

[^v2-c20-leftpad]: npm, ["kik, left-pad, and npm"](https://blog.npmjs.org/post/141577284765/kik-left-pad-and-npm.html) (23 March 2016), its account of the package withdrawal and restoration. The withdrawn package's padding function was famously eleven lines.

### 17. Source verification / bibliographic repair

**Before**

[^v2-c20-dennard]: Robert H. Dennard et al., "Design of Ion-Implanted MOSFET's with Very Small Physical Dimensions," *IEEE Journal of Solid-State Circuits* 9(5) (1974): 256–268; on the end of Dennard scaling in the mid-2000s, Hadi Esmaeilzadeh et al., "Dark Silicon and the End of Multicore Scaling," ISCA 2011. Process-node names such as "3 nm" are commercial labels, not measurements of any single feature. Interlude 3 covers the memory wall; the memory-bandwidth limit on model inference is a widely reported engineering constraint, to be sourced at merge.

**After**

[^v2-c20-dennard]: Robert H. Dennard et al., "Design of Ion-Implanted MOSFET's with Very Small Physical Dimensions," *IEEE Journal of Solid-State Circuits* 9(5) (1974): 256–268; Hadi Esmaeilzadeh et al., ["Dark Silicon and the End of Multicore Scaling"](https://doi.org/10.1145/2000064.2000108), ISCA 2011. Node names are not literal feature dimensions. On inference bottlenecks, Reiner Pope et al., ["Efficiently Scaling Transformer Inference"](https://arxiv.org/abs/2211.05102), MLSys 2023: the balance among arithmetic, memory traffic and communication depends on batching, sequence length and partitioning.

### 18. Source verification / bibliographic repair

**Before**

[^v2-c20-ntsb-volvo]: National Transportation Safety Board, *Vehicle Automation Report*, HWY18MH010 (2019), §1.9: the Volvo driver-assistance functions were disengaged under automated control because simultaneous operation was viewed as incompatible, citing likely misinterpretation of signals between radars using the same frequencies and the absence of a design to assign priority between braking commands from the two systems. [Docket copy](https://s3.documentcloud.org/documents/6540547/629713.pdf). The report does not say whether the Volvo system would have avoided or mitigated the crash. Wording to be confirmed against the docket PDF.

**After**

[^v2-c20-ntsb-volvo]: National Transportation Safety Board, *Vehicle Automation Report*, HWY18MH010 (2019), §1.9 ([docket copy](https://s3.documentcloud.org/documents/6540547/629713.pdf)), describes the shared-frequency interference risk and missing arbitration between braking commands. The [final investigation report, NTSB/HAR-19/03](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf), §2.2.1, concludes that deactivating Volvo's warning and braking without replacing their full capabilities removed safety redundancy. It also discusses postcrash simulations and the later integration of both systems; a counterfactual outcome for the exact collision is not established here.

### 19. Source verification / bibliographic repair

**Before**

[^v2-c20-crowdstrike]: Microsoft's estimate, published 20 July 2024 by David Weston, was about 8.5 million Windows devices, less than one percent of all Windows machines; CrowdStrike traced the crash to a faulty content update for its Falcon sensor. Thousands of flights were canceled. See, e.g., *Axios*, 24 July 2024, and *TechTarget*, "Explaining the largest IT outage in history."

**After**

[^v2-c20-crowdstrike]: David Weston, Microsoft, ["Helping our customers through the CrowdStrike outage"](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/) (20 July 2024): an estimated 8.5 million Windows devices, less than one percent, with disproportionate economic and societal impact because of their enterprise uses. The July 19 outage followed a faulty Falcon content update.

### 20. Source verification / bibliographic repair

**Before**

[^v2-c20-insteon]: Insteon's servers went offline around 15 April 2022 without notice; owners were warned not to factory-reset devices, since setup required Insteon's servers. Some local control kept working. *The Register*, ["Insteon cloud shutdown"](https://www.theregister.com/2022/04/19/insteon_cloud_shutdown/), 19 April 2022; Forrester, "Insteon And The Internet Of Bricks" (2022).

**After**

[^v2-c20-insteon]: The April 2022 outage disabled cloud-dependent functions, not every local device link. Insteon's new owners announced that hubs were returning online in ["A New Day for Insteon!"](https://www.insteon.com/blogs/news/a-new-day-for-insteon) (9 June 2022). HomeSeer's [local integration instructions](https://homeseer.com/insteon/) explain access to compatible hubs and interfaces without relying on Insteon's cloud. The example concerns a dependency and its interruption, not permanent destruction of every installation.

### 21. Source verification / bibliographic repair

**Before**

[^v2-c20-dao]: The DAO exploit of June 2016 and the Ethereum hard fork of July 2016; the unforked chain continued as Ethereum Classic. Amounts and dates to verify before print.

**After**

[^v2-c20-dao]: Ethereum Foundation, ["Hard Fork Completed"](https://blog.ethereum.org/en/2016/07/20/hard-fork-completed) (20 July 2016); the [execution specification](https://steel.ethereum.foundation/docs/execution-specs/specs/reference/src/ethereum/forks/dao_fork/dao.py.html) describes the irregular state change moving funds to a recovery contract. The old transaction history was not erased. ["Onward from the Hard Fork"](https://blog.ethereum.org/en/2016/07/26/onward-from-the-hard-fork) (26 July 2016) recognizes the continuing Ethereum Classic chain.

### 22. Canonical image-caption format; descriptive accessibility text remains in SVG

**Before**

![Two arrangements for the same source-layout change: direct readers all need revision; a translating adapter contains the revision while its contract remains unchanged.](assets/20-chapter/change-boundary.svg)

*Figure 20.1 — What must change together? A suitable boundary can contain one kind of change. A change to the meaning promised across that boundary can still require changes on both sides. This is an illustrative arrangement, not a measurement of maintenance costs.*

**After**

![*Figure 20.1 — What must change together? A suitable boundary can contain one kind of change. A change to the meaning promised across that boundary can still require changes on both sides. This is an illustrative arrangement, not a measurement of maintenance costs.*](assets/20-chapter/change-boundary.svg)

## Chapter 21

### 1. Not every autonomous control loop includes a human

**Before**

the other half of every loop. However intricate the tool, somewhere a person must interpret its output, a committee decide, a doctor choose, a driver look up.

**After**

the human part of these arrangements: the person interpreting an output, the committee deciding, the doctor choosing, the driver expected to look up.

### 2. A learned chunk is not invariably the entire problem

**Before**

a chess master's chunk is a whole position, and a nurse's is a whole patient

**After**

a chess master recognizes a familiar configuration of pieces, and a nurse a pattern of clinical signs

### 3. Reconstructive errors are possible, not universal on every recall

**Before**

Each time we recall something, we rebuild it, filling the gaps with whatever fits, and feel no seam between what was stored and what was supplied.

**After**

When we recall something, we can rebuild it, filling gaps with whatever fits, without feeling the seam between what was stored and what was supplied.

### 4. No evidence for universal accuracy across this collection of examples

**Before**

judgment arrives in a fraction of a second, usually right

**After**

judgment can arrive before we can explain it

### 5. Avoid adding four cumulative times and double-counting elapsed time

**Before**

with every term counted from the moment the handover becomes necessary

**After**

with the four terms measuring successive stages and the remaining window measured from the moment the handover becomes necessary

### 6. Remove unjustified universal response times and cases-per-day quota; retain scale contrast

**Before**

A person needs a few hundred milliseconds to react to the simplest signal, and well over a second to see a hazard and press a brake. A person reads a couple of hundred words a minute and can examine a few dozen cases in a day.

**After**

Even a simple reaction takes a fraction of a second; recognizing a surprising hazard, deciding and moving a foot to the brake takes longer. Reading a record and weighing a case take longer still.

### 7. Offloading effects depend on training and task

**Before**

The navigator who follows the blue dot doesn't learn the city; the pilot who rarely flies by hand flies worse by hand.

**After**

The navigator following the blue dot may learn less of the city; the pilot who rarely flies by hand can lose the practice the emergency will require.

### 8. Use established personal account without inventing specialist knowledge or a new meeting scene

**Before**

Interlude Δ's Body case had the whole pattern: specialists who each knew their part, and a son who could carry the pieces between them but had no seat at which they became one decision.

**After**

Interlude Δ's Body case shows the cost of leaving a son to carry a coupled physiological story between separate specialties.

### 9. Tenerife involved communication ambiguity as well as authority

**Before**

the crew's doubts were voiced too softly to stop him

**After**

radio confusion and a failure to turn the crew's doubts into a halt helped the error proceed

### 10. No universal impossibility of revising sacred values; preserve diagnostic charge and C32 route

**Before**

which no trade-off and no new evidence can move. They give communities their spine, and they make some disagreements unresolvable by argument.

**After**

treated as beyond trade-off, with contrary evidence heard as an attack on belonging. They give communities their spine, and can make a disagreement resist every argument addressed to its facts.

### 11. Specify a defensible empirical baseline rather than imply all forecasting scores coincide with random guesses

**Before**

barely beat random guessing among the possible outcomes and lost to simple statistical rules of thumb

**After**

often failed to outperform simple extrapolations of current trends

### 12. Separate published tournament evidence from reported comparison with a classified market; retain the substantive surprise

**Before**

predicted world events more accurately, year after year, than many professional analysts with access to classified information.

**After**

repeatedly outperformed other forecasting teams. The organizers also reported an advantage over an intelligence-community prediction market whose participants had classified information.

### 13. Source verification / bibliographic repair

**Before**

[^v2-c21-shared-information]: Garold Stasser and William Titus, "Pooling of unshared information in group decision making: Biased information sampling during discussion," *Journal of Personality and Social Psychology* 48 (1985): 1467–1478 (to verify at merge). The chapter extends the shared-information finding to authority and organizational routing; that extension is the book's, not the experiment's.

**After**

[^v2-c21-shared-information]: Garold Stasser and William Titus, ["Pooling of unshared information in group decision making: Biased information sampling during discussion"](https://doi.org/10.1037/0022-3514.48.6.1467), *Journal of Personality and Social Psychology* 48(6) (1985): 1467–1478. The chapter extends the shared-information finding to authority and organizational routing; that extension is the book's, not the experiment's.

### 14. Source verification / bibliographic repair

**Before**

[^v2-c21-tetlock]: Philip E. Tetlock, *Expert Political Judgment: How Good Is It? How Can We Know?* (2005); the hedgehog and fox are borrowed from Isaiah Berlin's essay *The Hedgehog and the Fox* (1953). Baselines (random guessing among the outcomes; simple extrapolation rules) to check against the book at merge.

**After**

[^v2-c21-tetlock]: Philip E. Tetlock, [*Expert Political Judgment: How Good Is It? How Can We Know?*](https://www.jstor.org/stable/j.ctt7spbt) (2005), especially chapter 2 on forecasting benchmarks. Relative performance depends on the question, time horizon and scoring comparison; the chapter uses the failure to beat simple extrapolation rather than a universal equivalence to guessing. The hedgehog and fox are borrowed from Isaiah Berlin's *The Hedgehog and the Fox* (1953).

### 15. Source verification / bibliographic repair

**Before**

[^v2-c21-superforecasting]: Philip E. Tetlock and Dan Gardner, *Superforecasting: The Art and Science of Prediction* (2015). The tournament was run by IARPA. Barbara Mellers et al., ["The Psychology of Intelligence Analysis: Drivers of Prediction Accuracy in World Politics"](https://journals.sagepub.com/doi/pdf/10.1177/1745691615577794), *Perspectives on Psychological Science* 10(3) (2015), on ability, knowledge, style, training, motivation and teaming together. The comparison with analysts holding classified information is as reported; to check at merge.

**After**

[^v2-c21-superforecasting]: Philip E. Tetlock and Dan Gardner, *Superforecasting* (2015); Barbara Mellers et al., ["Identifying and Cultivating Superforecasters as a Method of Improving Probabilistic Predictions"](https://doi.org/10.1177/1745691615577794), *Perspectives on Psychological Science* 10(3) (2015): 267–281. For the classified comparison, Tetlock's [2015 master class](https://edge.org/node/26472) explicitly attributes the reported advantage over an intelligence-community prediction market to David Ignatius's reporting; the underlying classified scores are not reproduced in the cited journal article.

### 16. Source verification / bibliographic repair

**Before**

[^v2-c21-complementarity]: Sidney W. A. Dekker and David D. Woods, "MABA-MABA or Abracadabra? Progress on Human–Automation Co-ordination," *Cognition, Technology & Work* 4 (2002): 240–244. On machines reading medical images, predicting protein structures and outplaying humans at chess and Go, the chapter relies on widely reported results (e.g., AlphaFold, 2020–2021); specific citations to be added at merge.

**After**

[^v2-c21-complementarity]: Sidney W. A. Dekker and David D. Woods, ["MABA-MABA or Abracadabra? Progress on Human–Automation Co-ordination"](https://doi.org/10.1007/s101110200022), *Cognition, Technology & Work* 4 (2002): 240–244. Task-specific examples: Scott Mayer McKinney et al., ["International evaluation of an AI system for breast cancer screening"](https://doi.org/10.1038/s41586-019-1799-6), *Nature* 577 (2020): 89–94; John Jumper et al., ["Highly accurate protein structure prediction with AlphaFold"](https://doi.org/10.1038/s41586-021-03819-2), *Nature* 596 (2021): 583–589; David Silver et al., ["A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play"](https://doi.org/10.1126/science.aar6404), *Science* 362 (2018): 1140–1144. These are specified performance comparisons, not proof that an entire profession is redundant.

### 17. Source verification / bibliographic repair

**Before**

[^v2-c21-af447]: Bureau d'Enquêtes et d'Analyses (BEA), *Final Report on the accident on 1st June 2009 to the Airbus A330-203 registered F-GZCP operated by Air France, flight AF 447 Rio de Janeiro–Paris* (July 2012).

**After**

[^v2-c21-af447]: Bureau d'Enquêtes et d'Analyses, *Final Report*, AF447 (July 2012), with the [official summary](https://bea.aero/fileadmin/uploads/tx_elyextendttnews/note05juillet2012.en.pdf). Unreliable airspeed indications, inappropriate control inputs, failure to recognize the stall, training and crew coordination all contributed. The report does not reduce the accident to one person or one missing rule.

### 18. Correct epigraph against the primary text; problem is a common quotation variant

**Before**

"The real problem is not whether machines think but whether men do." --- **B. F. Skinner**

**After**

"The real question is not whether machines think but whether men do." --- **B. F. Skinner**[^v2-c21-skinner]

### 19. Canonical image-caption format; descriptive accessibility text remains in SVG

**Before**

![Two schematic timelines from the moment a handover is needed to an irreversible consequence: in one, evidence, orientation, decision and intervention fit before the boundary; in the other, the person is still reconstructing the situation when it arrives.](assets/21-chapter/handover-window.svg)

*Figure 21.1 — The seconds the supervisor was never given. Understanding in time is not enough if the controls aren't available. An illustrative arrangement, not a reconstruction of any accident or a measured response time.*

**After**

![*Figure 21.1 — The seconds the supervisor was never given. Understanding in time is not enough if the controls aren't available. An illustrative arrangement, not a reconstruction of any accident or a measured response time.*](assets/21-chapter/handover-window.svg)

## Chapter 22

### 1. Stasis can retain active comparisons inside an uncorrectable arrangement

**Before**

they've stopped comparing, so nothing they sense can move them

**After**

their comparisons no longer revise what matters

### 2. Do not make a scoped design device a universal control theorem

**Before**

Every realignment begins in one.

**After**

The hold makes room for realignment.

### 3. Thermostats may use sampled/discrete control

**Before**

In a thermostat the comparison is continuous and needs no ceremony

**After**

In a thermostat the comparison is built into the loop and needs no ceremony

### 4. Delay is a risk factor, not sufficient for overshoot in every controller

**Before**

corrections overshoot, Chapter Δ's shower writ large

**After**

corrections can overshoot, Chapter Δ's shower writ large

### 5. Market-wide breakers use price thresholds, not human-speed delays

**Before**

were sized for disasters at human speed and never tripped

**After**

were triggered by larger market-wide falls and never tripped

### 6. SEC/CFTC describes a return toward balance, not exhausted total selling

**Before**

the selling exhausted itself, and prices began to recover

**After**

selling pressure eased, buying interest returned, and prices began to recover

### 7. Goal certainty is not a theorem of resistance; keep the ideological accusation

**Before**

A certain one has none, which is as true of states and ideologies, as my teenage years taught me, as it is of machines.

**After**

Certainty about the goal can instead turn correction into obstruction, a habit states and ideologies had demonstrated to me long before machines learned it.

### 8. Coordination problem does not establish that unilateral restraint never helps

**Before**

A lab that pauses while its rivals don't hasn't made the world safer; it has made itself second.

**After**

A lab that pauses while its rivals don't may surrender its lead without stopping the hazardous work elsewhere.

### 9. Preserve applied/earned fit without implying exhaustive scientific taxonomy, guaranteed generalization, developmental order or J/K reveal

**Before**

There are, finally, two ways to put a goal into anything. It can be applied from outside, as rules, filters, guardrails and laws that fence a behavior in, or earned from within, as values learned until they're part of how the thing works. Applied fit is fast and checkable, and it fails wherever the fence doesn't reach. Earned fit generalizes, slowly, and is hard to inspect. Children, institutions and models all start with the first and hope to grow into the second. Applied too hard, the first can block the second: a state that hires bureaucrats to enforce piety gets compliance in public and, in at least one teenager I knew well, an accountant of its hypocrisy. A pause belongs to the applied kind: it can stop a wrong move, but it can't make a right one.

**After**

In this book's terms, fit can be applied from outside, as rules, filters, guardrails and laws, or earned from within, as learned habits and values that become part of how a system works. The two can support or obstruct each other. A rule can protect the room in which judgment develops; it can also replace judgment with obedience. Learned fit can reach beyond a rulebook, or carry a prejudice wherever its owner goes. A state that hires bureaucrats to enforce piety gets compliance in public and, in at least one teenager I knew well, an accountant of its hypocrisy. So the ambition isn't to graduate from rules and throw them away. It's to let experience improve judgment while keeping rights and correction available when judgment fails. A pause can be imposed by a gate or become a practiced habit. Neither, by itself, supplies a worthy aim.

### 10. 2006 winner was the qualifying round, not the finals

**Before**

The next year, a player who simply let his engine play won the main event

**After**

The next year, a player who simply let his engine play won the qualifying main round

### 11. Do not imply all hybrid competitive chess ceased or was immediately dominated

**Before**

The centaur had a short career, even by the standards of mythological creatures.

**After**

The centaur's claim to being indispensable had a short career, even by the standards of mythological creatures.

### 12. Self-reported certainty is not calibrated confidence

**Before**

Calibration needs a machine that says how sure it is, and a person who sees often enough where it fails.

**After**

Calibration needs evidence of how reliable the machine is, and a person who sees often enough where it fails. A confidence display helps only if its confidence has been checked against outcomes; a confident voice is cheaper.

### 13. An accident is not a controlled experiment proving the mechanism

**Before**

Tempe, which Chapter 21 visited from the driver's seat, completed the experiment.

**After**

Tempe, which Chapter 21 visited from the driver's seat, shows why the question isn't academic.

### 14. Testing is not formal proof

**Before**

breaks things on purpose to prove they survive breakage

**After**

breaks things on purpose to test how they survive breakage

### 15. Avoid denying actual assurance practices in narrow AI applications

**Before**

None of it yet amounts to the assurance a bridge receives

**After**

For broadly capable agents, there is still no settled equivalent of a bridge's assurance process

### 16. Engines remained on the aircraft and were not both physically lost

**Before**

struck a flock of geese and lost both engines

**After**

struck a flock of geese and lost almost all thrust from both engines

### 17. AF447 had applicable procedures; recognition and trained response failed

**Before**

a crew whose rules ran out at night over the Atlantic and whose judgment for that moment hadn't been practiced

**After**

a crew who failed to recognize a stall at night over the Atlantic, and whose training had not prepared them adequately for that encounter

### 18. Mark authorial framework without claiming two exhaustive automatic biological mechanisms

**Before**

But systems also come into alignment on their own, in two ways.

**After**

The book's folding and unfolding offer another way to examine how fit is acquired and used.

### 19. Training/selection shape a structure without guaranteeing alignment even to past experience

**Before**

It's aligned not with the truth, but with the experience it was given

**After**

It's shaped not by truth alone, but by the experience it was given

### 20. An unpopular or unethical assigned objective is not necessarily inner misalignment

**Before**

Or it can unfold a capability in the service of an aim nobody agreed to, which is closer to what researchers mean by inner misalignment than the world simply moving on.

**After**

Or a learned system can pursue an aim different from the one its training was supposed to instill: inner misalignment, rather than merely a world that has moved on.

### 21. Replay is not sleep-only and does not guarantee no interference

**Before**

And a brain records the day quickly and replays some of it, in sleep, into slower stores, so that new experience joins the old without overwriting it.

**After**

And a brain can record an experience quickly and replay some of it, during sleep and wakefulness, helping new learning join older knowledge.

### 22. Use parliamentary count; avoid mixing defendants, convictions and an unconfirmed imprisonment total

**Before**

Between 1999 and 2015, more than 900 subpostmasters, the people who run local post offices, were prosecuted, most of them by the Post Office itself, and 236 went to prison.

**After**

More than 900 convictions became associated with Horizon evidence, involving subpostmasters and other branch workers; people lost livelihoods, reputations and, in some cases, their liberty.

### 23. Distinguish Act date, commencement and rebuttable presumption

**Before**

The same year Horizon arrived, the law of England and Wales changed: an older rule requiring proof that a computer had been working properly before its output could serve as evidence was replaced by a presumption that it had been.

**After**

An Act passed the same year Horizon arrived removed an older requirement to establish that a computer was working properly before relying on its records. The repeal took effect in 2000, leaving a presumption of proper operation unless evidence raised a doubt.

### 24. Retain haste critique without unsupported count of members admitting unread text

**Before**

with many members acknowledging they hadn't read all of it

**After**

amid objections that members had barely been given time to read it

### 25. Source verification / bibliographic repair

**Before**

[^v2-c22-flashcrash]: U.S. Commodity Futures Trading Commission and Securities and Exchange Commission, *Findings Regarding the Market Events of May 6, 2010* (30 September 2010), which traced the trigger to a single automated sell order of E-mini S&P 500 futures and described "hot potato" trading among high-frequency traders. The single-stock circuit-breaker pilot began in June 2010; the Limit Up–Limit Down plan replaced it from 2013 [verify dates]. The firm whose shares briefly traded at a penny was Accenture. The report and [CME Group's statement](https://investor.cmegroup.com/news-releases/news-release-details/cme-group-statement-joint-cftcsec-report-regarding-events-may-6) describe CME's Stop Logic pausing E-mini trading for five seconds at 2:45:28 p.m.; the market-wide circuit breakers were not triggered.

**After**

[^v2-c22-flashcrash]: CFTC and SEC, [*Findings Regarding the Market Events of May 6, 2010*](https://www.sec.gov/files/marketevents-report.pdf) (30 September 2010), describes the large automated E-mini sell order, high-frequency "hot potato" trading and Accenture's penny prints. CME Stop Logic paused E-mini trading for five seconds at 2:45:28 p.m. Eastern; market-wide breakers did not trigger. The single-stock pilot began in June 2010; Limit Up–Limit Down was phased in from April 2013. The ten-percent/five-minute description refers to the initial pilot, not every later security and threshold.

### 26. Source verification / bibliographic repair

**Before**

[^v2-c22-russell]: Stuart Russell, *Human Compatible: Artificial Intelligence and the Problem of Control* (2019). On corrigibility, Nate Soares et al., "Corrigibility" (2015), AAAI Workshop on AI and Ethics [verify].

**After**

[^v2-c22-russell]: Stuart Russell, *Human Compatible* (2019); Nate Soares et al., ["Corrigibility"](https://intelligence.org/files/Corrigibility.pdf) (2015), AAAI Workshop on AI and Ethics. Dylan Hadfield-Menell et al., ["The Off-Switch Game"](https://arxiv.org/abs/1611.08219) (2017), models conditions under which uncertainty about human utility can support deference. It does not establish that uncertainty alone makes every deployed agent corrigible.

### 27. Source verification / bibliographic repair

**Before**

[^v2-c22-vaccaro]: Michelle Vaccaro, Abdullah Almaatouq and Thomas Malone, "When combinations of humans and AI are useful: A systematic review and meta-analysis" (2024), *Nature Human Behaviour* 8(12): 2293–2303; 106 experiments and 370 effect sizes, from studies published January 2020 to June 2023. The pooled combination did worse than the better solo member (g = −0.23); the creation-task estimate was positive but its confidence interval crossed zero. The comparison with humans alone is to check against the paper at merge.

**After**

[^v2-c22-vaccaro]: Michelle Vaccaro, Abdullah Almaatouq and Thomas W. Malone, ["When combinations of humans and AI are useful: A systematic review and meta-analysis"](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/), *Nature Human Behaviour* 8 (2024): 2293–2303. Across 106 experiments published January 2020–June 2023, the pooled combination was below the better solo member (g = −0.23), but above humans alone (g = 0.64, 95% CI 0.53–0.74). The creation-task estimate was positive with a confidence interval crossing zero. These are pooled, task-dependent comparisons, not a result about every present or future partnership.

### 28. Source verification / bibliographic repair

**Before**

[^v2-c22-centaur]: Kasparov's first advanced-chess match was played in León in 1998 [verify]. On the PAL/CSS Freestyle tournaments, see ChessBase's reports: the 2005 event was won by Steven Cramton and Zackary Stephen ("ZackS"), and the main round of the second, in 2006, by Vigi Varkey running the Rybka engine without intervening.

**After**

[^v2-c22-centaur]: Kasparov's advanced-chess match in León (1998) and the PAL/CSS Freestyle tournaments: ChessBase's contemporary [2006 main-round results](https://en.chessbase.com/post/freestyle-tournament-vvarkey-wins-with-7-5-8/263), and tournament organizer Arno Nickel's ["Freestyle—the Formula 1 in Chess"](https://computerschach.de/Files/2008/Freestyle%20%E2%80%93%20the%20Formula%201%20in%20Chess.pdf) (2008), describe the 2005 ZackS win and Vigi Varkey's automated Rybka entry winning a main qualifying round in 2006. This was not the final tournament victory; human-assisted teams remained competitive.

### 29. Source verification / bibliographic repair

**Before**

[^v2-c22-loa]: Raja Parasuraman, Thomas B. Sheridan and Christopher D. Wickens, "A Model for Types and Levels of Human Interaction with Automation" (2000), *IEEE Transactions on Systems, Man, and Cybernetics, Part A* 30(3): 286–297 [verify pages].

**After**

[^v2-c22-loa]: Raja Parasuraman, Thomas B. Sheridan and Christopher D. Wickens, ["A Model for Types and Levels of Human Interaction with Automation"](https://doi.org/10.1109/3468.844354), *IEEE Transactions on Systems, Man, and Cybernetics, Part A* 30(3) (2000): 286–297.

### 30. Source verification / bibliographic repair

**Before**

[^v2-c22-leesee]: John D. Lee and Katrina A. See, "Trust in Automation: Designing for Appropriate Reliance" (2004), *Human Factors* 46(1): 50–80 [verify pages].

**After**

[^v2-c22-leesee]: John D. Lee and Katrina A. See, ["Trust in Automation: Designing for Appropriate Reliance"](https://pubmed.ncbi.nlm.nih.gov/15151155/), *Human Factors* 46(1) (2004): 50–80.

### 31. Source verification / bibliographic repair

**Before**

[^v2-c22-miles]: Nidhi Kalra and Susan M. Paddock, *Driving to Safety: How Many Miles of Driving Would It Take to Demonstrate Autonomous Vehicle Reliability?* (RAND Corporation, 2016) [verify figures].

**After**

[^v2-c22-miles]: Nidhi Kalra and Susan M. Paddock, [*Driving to Safety: How Many Miles of Driving Would It Take to Demonstrate Autonomous Vehicle Reliability?*](https://www.rand.org/pubs/research_reports/RR1478.html) (RAND, 2016). The required distance depends on the chosen outcome, baseline, confidence and margin of improvement; hundreds of millions to billions describes comparisons involving rare injuries or fatalities, not every performance measure.

### 32. Source verification / bibliographic repair

**Before**

[^v2-c22-evalaware]: Joe Needham, Giles Edkins, Govind Pimpale, Henning Bartsch and Marius Hobbhahn, "Large Language Models Often Know When They Are Being Evaluated" (2025), arXiv:2505.23836. The best model reached an AUC of 0.83 against a human baseline of 0.92.

**After**

[^v2-c22-evalaware]: Joe Needham et al., ["Large Language Models Often Know When They Are Being Evaluated"](https://arxiv.org/html/2505.23836v1) (May 2025), arXiv:2505.23836. The best model reached an AUC of 0.83 on transcript classification against a small human baseline of 0.92. Recognizing evaluation transcripts is not itself evidence of deliberately deceptive behavior.

### 33. Source verification / bibliographic repair

**Before**

[^v2-c22-systemcard]: Anthropic, *Claude Sonnet 4.5 System Card* (September 2025), describing a political-sycophancy test in which the model said it suspected it was being tested; Apollo Research, one of the outside evaluators, said it couldn't rule out that low deception rates were partly driven by this awareness.

**After**

[^v2-c22-systemcard]: Anthropic, [*Claude Sonnet 4.5 System Card*](https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd/Claude%20Sonnet%204.5%20System%20Card.pdf) (September 2025), transcript 7.2.A, p. 58, contains the political-sycophancy test quoted here. The report also discusses evaluation awareness as a limitation on interpreting behavior under test.

### 34. Source verification / bibliographic repair

**Before**

[^v2-c22-horizon]: Post Office Horizon IT Inquiry; *Bates v Post Office Ltd (No 6) "Horizon Issues"* [2019] EWHC 3408 (QB). The presumption followed a Law Commission recommendation and replaced section 69 of the Police and Criminal Evidence Act 1984, repealed by the Youth Justice and Criminal Evidence Act 1999. The [Post Office (Horizon System) Offences Act 2024](https://www.legislation.gov.uk/ukpga/2024/14/contents/enacted) came into force on 24 May 2024 and quashed convictions meeting its statutory criteria; Scotland quashed its convictions by separate legislation in June 2024. Horizon was supplied by ICL, later Fujitsu.

**After**

[^v2-c22-horizon]: House of Lords Library, [*Post Office (Horizon System) Offences Bill*](https://lordslibrary.parliament.uk/research-briefings/lln-2024-0023/) (2024), records over 900 convictions associated with Horizon evidence. *Bates v Post Office Ltd (No 6)* [2019] EWHC 3408 (QB) addresses the bugs. Section 69 of PACE 1984 was repealed by [section 60 of the Youth Justice and Criminal Evidence Act 1999](https://www.legislation.gov.uk/ukpga/1999/23/section/60), effective 14 April 2000. The resulting common-law presumption was rebuttable; it did not formally remove the prosecution's burden to prove the offence. The [Post Office (Horizon System) Offences Act 2024](https://www.legislation.gov.uk/ukpga/2024/14/contents/enacted) quashed qualifying convictions from 24 May 2024; Scotland legislated separately. The chapter's "pause repealed" is a systems interpretation of that evidential change.

### 35. Source verification / bibliographic repair

**Before**

[^v2-c22-patriot]: The USA PATRIOT Act was signed on 26 October 2001; on the narrowing of bulk collection, see *ACLU v. Clapper* (2d Cir. 2015) and the USA FREEDOM Act (2015).

**After**

[^v2-c22-patriot]: Official roll calls: [House, 24 October 2001](https://clerk.house.gov/Votes/2001398), 357–66; [Senate, 25 October 2001](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1071/vote_107_1_00313.htm), 98–1. The USA PATRIOT Act was signed on 26 October. The Congressional Record preserves objections to the compressed reading and deliberation time. On later limits to bulk collection, see *ACLU v. Clapper* (2d Cir. 2015) and the USA FREEDOM Act (2015).

### 36. Source verification / bibliographic repair

**Before**

[^v2-c22-parkinson]: Daniel Weintraub et al., "Impulse Control Disorders in Parkinson Disease: A Cross-Sectional Study of 3090 Patients" (2010), *Archives of Neurology* 67(5): 589–595 [verify].

**After**

[^v2-c22-parkinson]: Daniel Weintraub et al., ["Impulse Control Disorders in Parkinson Disease: A Cross-Sectional Study of 3090 Patients"](https://pubmed.ncbi.nlm.nih.gov/20457959/), *Archives of Neurology* 67(5) (2010): 589–595, found an association between dopamine-agonist treatment and impulse-control disorders. The analogy concerns the risks of both excessive restraint and insufficient restraint, not a proposal to medicate institutions.

### 37. Source verification / bibliographic repair

**Before**

[^v2-c22-organs]: Action held under restraint until selected: Jonathan W. Mink (1996), *Progress in Neurobiology* 50: 381–425; Peter Redgrave, Tony J. Prescott and Kevin Gurney (1999), *Neuroscience* 89: 1009–1023. Fast and slow memory systems and replay: James L. McClelland, Bruce L. McNaughton and Randall C. O'Reilly (1995), *Psychological Review* 102: 419–457. Interlude 21 supplies the circuitry; the chapter borrows functions, not a one-to-one map of brain parts to institutions. [verify page numbers]

**After**

[^v2-c22-organs]: Jonathan W. Mink, ["The basal ganglia: focused selection and inhibition of competing motor programs"](https://pubmed.ncbi.nlm.nih.gov/9004351/), *Progress in Neurobiology* 50 (1996): 381–425; Peter Redgrave, Tony J. Prescott and Kevin Gurney, ["The basal ganglia: a vertebrate solution to the selection problem?"](https://pubmed.ncbi.nlm.nih.gov/10362291/), *Neuroscience* 89 (1999): 1009–1023. On complementary learning systems: James L. McClelland, Bruce L. McNaughton and Randall C. O'Reilly, ["Why There Are Complementary Learning Systems in the Hippocampus and Neocortex"](https://web.stanford.edu/~jlmcc/papers/McCMcNaughtonOReilly95.pdf), *Psychological Review* 102 (1995): 419–457. These are accounts of distributed action selection and learning, not an anatomy of seven institutional offices; "day" and "night" are a metaphor, since replay also occurs during wakefulness.

### 38. Source verification / bibliographic repair

**Before**

[^v2-c22-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapters IX ("The Mock Turtle's Story") and X ("The Lobster Quadrille"), with John Tenniel's illustrations.

**After**

[^v2-c22-carroll]: Lewis Carroll, [*Alice's Adventures in Wonderland*](https://www.gutenberg.org/files/11/11-h/11-h.htm) (1865), chapters IX ("The Mock Turtle's Story") and X ("The Lobster Quadrille"), with John Tenniel's illustrations.

### 39. Acknowledge the letter's explicit verification and government-backstop proposals; criticize missing implementation, not imaginary omission

**Before**

Whatever one thinks of the danger, the mechanism was missing: the letter asked every competitor to volunteer at once, offered no way to verify who had, and left the cost of waiting to fall on whoever went first.

**After**

Whatever one thinks of the danger, the machinery was missing. The letter called for a verifiable pause and, failing that, a government moratorium; neither a working verification system nor a binding agreement came with the signatures. Meanwhile, the cost of waiting fell on whoever went first.

### 40. Source verification / bibliographic repair

**Before**

[^v2-c22-fli]: Future of Life Institute, "Pause Giant AI Experiments: An Open Letter" (22 March 2023), listing 31,810 signatures; on the removal of false signatures, *Tech Policy Press* (29 March 2023); Eliezer Yudkowsky, "Pausing AI Developments Isn't Enough. We Need to Shut It All Down," *Time* (29 March 2023) [verify date].

**After**

[^v2-c22-fli]: Future of Life Institute, ["Pause Giant AI Experiments: An Open Letter"](https://futureoflife.org/open-letter/pause-giant-ai-experiments/) (dated 22 March 2023), calls for a verifiable six-month pause and a government moratorium if voluntary action fails. Contemporary reporting documented false signatures and their removal. Eliezer Yudkowsky, ["Pausing AI Developments Isn't Enough. We Need to Shut It All Down"](https://time.com/6266923/ai-eliezer-yudkowsky-open-letter-not-enough/) (29 March 2023), gives the more stringent position. The chapter criticizes the absence of an implemented agreement, not the absence of policy proposals.

### 41. Supply the verified epigraph locator

**Before**

--- **Edward Gibbon**, *The History of the Decline and Fall of the Roman Empire*

**After**

--- **Edward Gibbon**, *The History of the Decline and Fall of the Roman Empire*[^v2-c22-gibbon]

### 42. Canonical image-caption format; descriptive accessibility text remains in SVG

**Before**

![A human and a machine propose and question each other, check against evidence from the world, pass agreement and disagreement through a separate authorization gate that permits or holds an action while essential work continues, and feed outcomes back into review; affected parties can challenge the result.](assets/22-chapter/correctable-partnership.svg)

*Figure 22.1 — A partnership with a way to disagree. Each box names a function, not a guarantee: the evidence may turn out to be shared, the hold may lack authority, and the outcomes may never change practice.*

**After**

![*Figure 22.1 — A partnership with a way to disagree. Each box names a function, not a guarantee: the evidence may turn out to be shared, the hold may lack authority, and the outcomes may never change practice.*](assets/22-chapter/correctable-partnership.svg)
