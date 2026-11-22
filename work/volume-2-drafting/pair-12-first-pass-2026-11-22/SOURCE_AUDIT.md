# Rung 12 — first-pass source audit

Checked 22 November 2026. This audit supports the revision requests and new figures. It is not an assertion that all 62 incoming notes have undergone a final bibliographic audit. Incoming source files and canon remain untouched.

## Checked primary/official sources and what they settle

| Source | Finding relevant to this review |
|---|---|
| [David Tong, Statistical Physics, section 5](https://davidtong.org/pdfs/teaching/statistical-physics/statphys5.pdf), with [author's lecture index](https://davidtong.org/teaching/statistical-physics/) | Reviewed the Ising, Landau and duality framework. Use the model's constraints, finite-temperature distinction in 1D, appropriate statistical ensembles and low/high-temperature duality. The social extension and comparison with a line graph are our interpretation, not consequences established in these lectures. |
| [Kramers and Wannier, 1941, Part I](https://doi.org/10.1103/PhysRev.60.252) | Publication identifier matches the incoming note; final adoption should retain the self-duality/single-transition condition and distinguish the exact mapping from the social analogy. Technical substance cross-checked in Tong rather than claiming a new complete reading of the original paper. |
| [Erker et al., Autonomous Quantum Clocks (2017)](https://arxiv.org/abs/1609.06704), [journal](https://doi.org/10.1103/PhysRevX.7.031022) | Clock performance/entropy tradeoffs in a specified autonomous model. The incoming note's caveat is more careful than the main text. |
| [Pearson et al., Measuring the Thermodynamic Cost of Timekeeping (2021)](https://arxiv.org/abs/2006.08670), [journal](https://doi.org/10.1103/PhysRevX.11.021029) | Experimental classical-clock result. It does not certify a universal cost law for all physically possible clocks or all record creation. |
| [Meier et al. (2025)](https://www.nature.com/articles/s41567-025-02929-2), [preprint](https://arxiv.org/abs/2407.07948) | Correct title, authors, publication date and pages confirmed; abstract and indexed publication text read. Autonomous many-body clock model gives exponential precision scaling with entropy dissipation through coherent transport. Proposed enrichment, not experimental proof or a zero-cost universal clock. |
| [Margolus and Levitin](https://arxiv.org/abs/quant-ph/9710043), [author-hosted paper](https://people.csail.mit.edu/nhm/max-speed.pdf) | Speed limit uses energy above the ground state. It bounds possible distinguishable evolution; it does not force hot systems to compute or evolve observably. |
| [Feynman Lectures III, chapter 7](https://www.feynmanlectures.caltech.edu/III_07.html) | The incoming chapter reference is relevant. The actual repair also follows directly from unitary evolution: an energy eigenstate changes by common phase; an energy-diagonal mixture is stationary. Coherent relative phases can change observables. |
| [Jacobson, 1995](https://arxiv.org/abs/gr-qc/9504004) | Verified author, publication and abstract assumptions: horizon-area entropy plus Clausius relation, local Rindler horizons, energy flux and Unruh temperature. The sound-wave analogy is his. |
| [Zych et al., 2011](https://arxiv.org/abs/1105.4531) | Verified publication and proposed internal-clock interferometry. Quantum proper-time effects can be calculated on a classical gravitational background; the example does not await a complete quantum-gravity theory. |
| [Hamilton and Lisle](https://arxiv.org/abs/gr-qc/0411060), [journal](https://doi.org/10.1119/1.2830526) | Verified river-model source and coordinate setting for the horizon figure. Figure null slopes were derived directly from the radial Painlevé–Gullstrand metric and numerically checked. |
| [MICROSCOPE final paper](https://arxiv.org/abs/2209.15487), [experimental laboratory summary](https://www.lkb.fr/en/the-final-results-of-the-microscope-mission-reach-record-precision/) | Relevant precision is a few parts in 10^15. Incoming journal reference PRL 129, 121102 is consistent. |
| [BIPM 2022 Resolution 4](https://www.bipm.org/en/cgpm-2022/resolution-4) | The decision was to increase the permitted UT1–UTC difference in or before 2035. Keep this as the adopted decision known within the manuscript's diagnostic frame; do not casually replace it with a later policy announcement. |
| [BIPM second-redefinition programme](https://www.bipm.org/en/redefinition-second) and [FAQ](https://www.bipm.org/en/faq-redefinition-second) | Optical redefinition concerns improved realization while preserving continuity of the unit. Around-2030 roadmap is conditional, not a claim that a different length of second is about to be selected. Later changes belong in a dated publication check, not silently inside the March 2026 narrator. |
| [Nobel 2017 scientific background](https://www.nobelprize.org/prizes/medicine/2017/advanced-information/) | Drosophila foundational mechanism versus the mammalian CLOCK/BMAL1 explanation must be distinguished. |
| [Toshiba, CMOS metastability](https://toshiba.semicon-storage.com/eu/semiconductor/knowledge/e-learning/cmos-logic-usage-considerations/usage-11.html) | Latch metastability involves an unstable equilibrium. The comparison with a supercooled liquid's free-energy minimum needs repair; synchronizers limit unresolved states reaching later logic. |
| [Corbett et al., Spanner (2012)](https://research.google.com/archive/spanner-osdi2012.pdf) and [Google technical explanation](https://cloud.google.com/blog/products/databases/strict-serializability-and-external-consistency-in-spanner) | TrueTime/commit wait is used with transaction and replication machinery. Do not assign all consistency to waiting alone. |
| [Carroll, chapter VII, Standard Ebooks text](https://standardebooks.org/ebooks/lewis-carroll/alices-adventures-in-wonderland/john-tenniel/text/chapter-7) | Exact text retrieved after Gutenberg returned 503 and the browser reader could not process XHTML. Alice asks “**But** what happens when you come to the beginning again?”; the draft has “And.” The Hatter's quarrel and the inability to wash are linked, but washing is not presented as a cure for stopped Time. |

## Direct calculations and reasoning

These are not newly reported experimental results:

- Landau-model stationary points and stability; critical spherical-nucleus radius and scaled barrier.
- Two paths in Minkowski spacetime: 10 years versus 8 at the specified speed.
- Near-Earth held-clock shift of approximately 9.43 ps per day per metre.
- Schwarzschild radial causal cones in a horizon-regular coordinate chart.
- Integration of constant velocity; common phase versus an energy-diagonal mixture; a speed bound versus guaranteed activity.
- The proposal that bare possibility does not itself specify a measure or transition relation is a logical criticism of this draft's inference, not a claim that emergent time has been disproved.

## Remaining adoption checks

All incoming note identifiers are inventoried in `input-audit.json`. No reference lacks a definition, and no definition is unused. The remainder of the bibliography is **not individually certified in this first pass**. Before final merge, verify edition/page details and exact quotations where used, add stable primary links, and distinguish the following extra claims from the scope of their supplied citations:

- Anderson's glass quotation and exact location; Landau/Anderson/Ising/Peierls/Onsager bibliographic details; the intended conditions in Scheffer's examples and the social extension of Taleb/Blyth.
- Newton/Motte wording, Leibniz correspondence, Einstein's “happiest thought,” Wheeler wording and the paired Hafele–Keating articles.
- Page–Wootters and Moreva's experimental illustration, time-crystal realization dates, NANOGrav and Planck numerical statements, and any exact contemporary clock-performance figure retained after revision.
- Horvath 2013 versus later disease/mortality prediction sources; scope and disputed interpretation of adult hippocampal neurogenesis; the neuroscience source for the subjective-present window.
- Chronometry and railway-history details, Huygens design versus construction dates, radio-carbon calibration if expanded, and the exact deployment scope of NTP/PTP statements.
- Bell's locality assumptions; CPT/T-violation conditions; Penrose's measure-dependent estimate; the debated Compton-clock interpretation; Lorentz-invariant versus Lorentz-violating discreteness models.

Some are sound familiar statements; the purpose is not to manufacture doubt, but to avoid calling memory-supplied notes a completed source audit. A revised passage may remove or alter a claim, so verify the final wording rather than spending the author's attention on corrections to text being replaced.
