from pathlib import Path
import json,re,html
R=Path(__file__).resolve().parents[1]
(R/'README.md').write_text('''# Rung 12 — adopted Fable revision

22 November 2026. The author returned revised `fable/chapter-12.md` and `fable/interlude-12.md` and authorized a merge if the requested work was satisfactorily addressed. Both hashes differ from the first-pass packet. This completes the adoption; no further drafting request is pending.

## Editorial result

- Adopt the deepened macrostate chapter and time interlude, with the personal openings, jokes, ceremonial transitions and closing lines intact.
- Adopt Alice's distinction between successful activity that preserves reorganization and success that spends that capacity. Retain the tea-party yawn and the comparative research challenge.
- Adopt Bob's explicit neighbor/measure/transition assumptions, separate duration from direction, keep the cheapest-step proposal and black-hole-symmetry question as wagers. The availability of alternatives alone does not force motion; one remaining sentence making that inference was repaired.
- Keep the chapter's duality question, Δ remainder callback, six opportunity axes, and the interlude's entropy-gap reading. No new conventional doctrine replaces them.
- Install the four previously prepared grayscale figures, with the three small label fixes requested by Fable.

## Final local changes

`local-repairs.json` gives the exact A/B prose repairs; `*-incoming-to-adopted.diff` also includes source-note work. Main corrections: interval units; negative gravitational potential; unchanging laws versus changing spacetime in Noether's application; relational rather than external time in Wheeler–DeWitt; quantum-clock experiments do not await full quantum gravity; boundary conditions for outgoing radiation; conditional CPT/Bell statements; entropy production per tick versus a universal heat price; scope of stationary-state coherence; and mortality rather than an unsupported broader disease claim. The repeated smooth-start sentence and repeated absolute GR-test claim were shortened. One incidental “oldest specimen” superlative was removed from Bible because Body is plainly older.

No autobiographical event was invented or polished. Prior canon's two superseded OLD watch blocks were not restored as facts. Their exact contents and the integrated ADD instruction are in `ANNOTATIONS.md`. Incoming AI/DIAGRAM/OVERLAP comments are preserved. One corrected Newton quotation uses Motte's “regard” rather than the later “relation” variant, with modernized spelling identified.

## Checks and provenance

- Original and incoming snapshots, their hashes, and canon-to-adopted diffs retained.
- All 67 native source-note references resolve, with no duplicate or orphan definitions.
- 52 article DOI records checked directly against Crossref publisher metadata; those records establish bibliography, not by themselves every substantive claim. Targeted mechanism/source review and its limits are in `SOURCE_AUDIT.md` and the first-pass audit.
- Four SVGs rendered and visually inspected at reading width; mathematical checks recorded. Twelve display equations converted through Pandoc/MathML and previewed.
- Structured manuscript validation, local links and active-source hashes checked after installation.
- The unrelated author edit to `work/VOLUME_CLOSING_MOVEMENTS.md` is preserved and excluded from this commit. No incoming provenance file is changed. No publication is invoked.

## Remaining scholarly/editorial work

The speculative measures and transition rules remain research obligations, not merge defects. The clock-redefinition roadmap and experimental milestones merit a dated check before publication without silently moving Volume II beyond its March 2026 diagnostic frame. Full bibliography migration, publisher print layout and whole-book style passes remain separate work. This audit is not a claim to have reread every cited monograph cover to cover.
''')
meta=json.loads((R/'doi-metadata.json').read_text())
# Correct the actual count rather than relying on prose draft.
p=R/'README.md';p.write_text(p.read_text().replace('52 article DOI records',f'{len(meta)} article DOI records'))
lines=['# Rung 12 — adoption source audit\n\nChecked 22 November 2026. Read with the [first-pass audit](../pair-12-first-pass-2026-11-22/SOURCE_AUDIT.md). The earlier mechanism checks were reused where the claim did not change. Bibliographic verification and substantive verification are distinguished below.\n',
'''## Claims that needed a final decision

| Anchor | Evidence and disposition |
|---|---|
| Landau, Ising, duality, nucleation | Tong's author-hosted statistical-physics notes, plus the verified original-paper records below. Ensemble/short-range/zero-field/single-transition conditions are explicit. Curves checked analytically. Institutional interpretation stays an analogy and inquiry. |
| Energy in expansion | Noether 1918/English translation; MTW ch. 20, with §20.4 excerpt checked for the nonlocalizable gravitational-energy point. Repaired the inference from unchanging fundamental laws to a conserved energy in a time-dependent background. Covariant local stress-energy balance is retained. |
| Quantum clocks | Erker/Pearson and the checked 2025 Meier abstract/publication text. Tradeoff is entropy per tick within models, not universal doubled heat. Zych's primary proposal explicitly uses classical curved spacetime; corrected the contrary sentence. |
| Duration, direction, origin | Direct dimensional/logical check. Equal entropy changes need not take equal time; specifying a special beginning is not deriving it. Bob now names additional structure rather than deriving motion from possibility alone. S014/S044 retain the stronger authorial proposal. |
| Stationary states | Feynman III.7 and direct unitary-evolution calculation. Fixed Hamiltonian and isolation are stated; an energy-diagonal thermal mixture need not evolve observably. |
| Bell/CPT | Hensen et al. 2015 and the Christenson/Lees original reports. Distinguish tested local hidden-variable models from all determinism; state the standard QFT assumptions for CPT. |
| Epigenetic age | Horvath 2013; Marioni 2015 full text at https://pmc.ncbi.nlm.nih.gov/articles/PMC4350614/. The latter tests all-cause mortality, not the manuscript's extra disease claim; narrowed the sentence. |
| Perceptual present | Eagleman's author-hosted 2008 review (https://eagleman.com/papers/EaglemanCurrOpinionNeuro_TimeIllusions_2008.pdf), especially temporal-order/simultaneity discussion. Windows vary by task and modality. No single universal “now” duration asserted. |
| Electronic metastability | Toshiba's technical explanation, checked in first pass. Synchronizers lower propagation risk; physical unstable equilibrium differs from a metastable free-energy minimum. |
| Chronometry | Science Museum Group's Coster/Huygens collection record confirms the 1656/1657 sequence. Hafele–Keating original abstracts confirm 1971 flights and separate 1972 predicted/observed articles. Ashby supplies GPS account; Chou/Bothwell publications checked. |
| Time standards | BIPM SI definition and 2022 Resolution 4 checked. Conditional optical roadmap retained; later 2026 decisions deliberately not injected into the frozen narrator's present. |
| Exact quotations | Carroll's chapter VII retrieved in first pass from Standard Ebooks: “But,” not “And”; washing does not cure stopped Time. Newton's Motte translation checked in the Definitions/Scholium transcription at https://emend.press/principia.html: “without regard,” with spelling modernized. Einstein's 1920 recollection/document identity corroborated by the reproduced passage at Lawrence Berkeley Laboratory; Princeton's former direct page now redirects to a new database. |
| Wheeler / biggest blunder | Wheeler/Ford book attribution retained. Gamow's reported recollection is distinguished from a documented direct Einstein remark; no unverified page locator added. |
| Glass and suppression of volatility | Anderson's correct Science item is DOI ending `1615-e`, pp. 1615–1616. Taleb/Blyth's author-hosted original essay at https://fooledbyrandomness.com/ForeignAffairs.pdf checked; it supports their argument, not a universal empirical law. |
| Horizons and light cones | Hamilton–Lisle original paper, coordinate chart and radial null-slope calculation. Figure shows local tangents in ingoing Painlevé–Gullstrand coordinates, not complete light rays or local superluminal motion. |

## Bibliographic records checked

The following DOI endpoints returned matching titles/authors/publication data. Full publisher metadata is saved in `doi-metadata.json`. This does not certify every sentence of each paper; primary abstracts/texts were consulted for the disputed mechanisms above and in the first-pass audit.

| Key | Title | DOI | Pages/article |
|---|---|---|---|
''']
for d in meta:
 title=html.unescape(re.sub('<[^>]+>',' ',d['title'][0]));title=' '.join(title.split())
 lines.append(f"| {d['key']} | {title} | [{d['DOI']}](https://doi.org/{d['DOI']}) | {d.get('page') or d.get('article-number') or 'article ID in manuscript'} |\n")
lines.append('''
## Other notes and access limits

Existing books (Meadows, Taleb, Debenedetti, Goldenfeld, Albert, Penrose, Barbour, Rovelli, Sobel, Taylor/Wheeler, Greene, Pais) retain recoverable title/year/section citations rather than invented exact-page locators. Mechanisms were cross-checked with the accessible technical sources above and the prior audit; this is not a new cover-to-cover monograph review. Landau's historical 1937 citation is retained, with the model independently checked in Tong. Newton and Carroll are public-domain primary texts. IEEE/RFC/BIPM/Nobel and Spanner references use institution/author-hosted sources. No DOI or book chapter was silently treated as proof of a social or cosmological wager.

Crossref search queries initially returned rate-limit errors and a few wrong-title hits. Those candidate results were rejected; the successful direct DOI checks are the verification record. No unsupported hit from `crossref-metadata.json` was adopted. The publication-ready text contains no visible “AI-added; verify” instructions; provenance is retained in hidden comments and exact source snapshots.
''')
(R/'SOURCE_AUDIT.md').write_text(''.join(lines))
print('Records written, DOI checks:',len(meta))
