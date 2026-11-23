from pathlib import Path
import json,re,difflib,hashlib
R=Path(__file__).resolve().parents[1]
# Last small mechanics, plus the primary text inspected during the final check.
p=R/'proposed/13-chapter.md';s=p.read_text().replace('An English translation appears in','An English translation of Langevin’s paper appears in');p.write_text(s)
p=R/'proposed/13-interlude.md';s=p.read_text().replace("a milieu in Chapter Δ's word, (Chapter 1's", "a milieu in Chapter Δ's word (Chapter 1's");s=s.replace('The quoted phrase is in section “Of personal identity”;','The quoted phrase is in [section “Of personal identity”](https://davidhume.org/texts/t/1/full);');p.write_text(s)
rows=json.loads((R/'local-edits.json').read_text())
for x in rows:
 if x['before'].startswith('The psychologist Eldar'):
  x['after']='One influential account of scarcity holds that a shortage of money or time can also consume mental bandwidth:'
  # Exact current wording recorded below if sentence differs.
  t=(R/'proposed/13-chapter.md').read_text();m=re.search(r'One influential account[^:]+:',t)
  if m:x['after']=m.group()
rows.append({'unit':'interlude','class':'B','before':"a milieu in Chapter Δ's word, (Chapter 1's",'after':"a milieu in Chapter Δ's word (Chapter 1's",'reason':'Remove a dangling comma before the parenthetic qualification.'})
(R/'local-edits.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
log=['# Local review and adoption log','', '22 November 2026. Incoming Fable is the drafting base; prior canon and Claude are preservation witnesses. Categories A/B follow the adopted merge guidelines. Recovery entries restore older authorial wording; no speculative thesis was removed. Complete diffs also include source notes, figure links and canonical header paths.','']
for k,x in enumerate(rows,1):
 log += [f"## {k}. {x['unit'].title()} — {x['class']}",'',x['reason'],'','Before:','', '> '+x['before'],'','After:','', '> '+x['after'],'']
log += ['## Source notes and figures','', 'Bibliographic corrections and limiting conditions are recorded in SOURCE_AUDIT.md and in the complete incoming-to-adopted diffs. New notes cover the adapted Borges epigraph, the comfits test, the registration wager, binding data and MHC context. The two requested interlude figures and one explanatory chapter figure are added without removing their request comments.','', '## C/D dispositions','', 'Kept the Alice title, conjecture, comfits and thimble ending. Kept Bob’s title, bullet-hole image, wafer inversion, dark-sector swings, recipe/address connection and closing paragraph. Smallest-mark ontology is still the author’s wager, not replaced by standard QFT. The physical assumptions do not certify that wager. New precision notes describe what it still has to earn; see ledger S045/S046. No larger drafting round is needed.','']
(R/'REVIEW.md').write_text('\n'.join(log))
(R/'diffs').mkdir(exist_ok=True)
for unit in ['chapter','interlude']:
 final=(R/'proposed'/f'13-{unit}.md').read_text()
 for base in ['incoming','prior-canon','claude']:
  old=(R/'sources'/f'{base}-13-{unit}.md').read_text()
  diff=''.join(difflib.unified_diff(old.splitlines(True),final.splitlines(True),fromfile=f'{base}/13-{unit}.md',tofile=f'adopted/13-{unit}.md'))
  (R/'diffs'/f'{base}-to-adopted-13-{unit}.diff').write_text(diff)
notes={}
for unit in ['chapter','interlude']:
 t=(R/'proposed'/f'13-{unit}.md').read_text()
 notes[unit]=[{'key':m.group(1),'text':m.group(2)} for m in re.finditer(r'^\[\^([^\]]+)\]: (.+)$',t,re.M)]
(R/'source-notes.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
(R/'PRESERVATION.md').write_text('''# Preservation review

The complete inputs and hashes are retained in `sources/` and `input-hashes.json`. Canon was clean at intake, at commit a8352dd. Its rung 13 history includes the 29 September canonical baseline and 9 October notes/edits. The chapter’s apparent large reduction from prior canon includes an extensive duplicate `_NOTES` draft, retained exactly in `CANON_NOTES_TRAILER.md`; it is not a large deletion of distinct memoir.

The flight/vest image, LinkedIn and Anti-Storybook versions, childhood sensitivity, faith, parental education, Seattle/marriage, AI winters and Vancouver threads survive. Incoming Fable already leaves Sam’s explicit “A Brownian Biography” placeholder. That is still an author task, not an invitation to fabricate a smoother continuous life history. The older interlude outline and duplicate fields-to-feelings exposition add no missing personal incident and remain in the snapshot.

Four small recoveries in Union South restore the older cadence: “A graph,” “(just not enough),” “even it will eventually spit out,” and “(for her, anyway).” The Lemuria setup, uncomfortable exchange, Tiedemann and lemur jokes remain. Its measurement/category-system reflection carries the earlier author annotation, which is archived verbatim in `AUTHOR_ANNOTATIONS.md`.

Both endings, all incoming AI/DIAGRAM/OVERLAP comments, the holon/milieu distinction, Δ and rung 12 callbacks, Wald’s forward pointer to Chapter 14, and all Alice/Bob thesis images are retained. No cryptocurrency, new memoir or new closing ceremony has been introduced. The Borges epigraph wording is retained and marked as an adapted translation because it is not verbatim in the identified edition.

The pre-merge interlude’s actual SHA-256 differed from its old manifest entry. The actual file was preserved and used for comparison; only after adoption is the manifest reconciled to the new canonical text. No stale manifest copy was used to overwrite it.
''')
(R/'SOURCE_AUDIT.md').write_text('''# Rung 13 source and mechanism audit

22 November 2026. This is a claim-focused check, not a claim to have reread every cited book or independently replicated the experiments. All 56 final source notes were reviewed for their claim, location, metadata and qualifications. `doi-metadata.json` retains 47 DOI lookups: 46 resolved through metadata services; the Kramers lookup was rate-limited and resolved against the original paper instead. DOI resolution verifies bibliography, not the truth of a paper. Primary papers, official tables, original texts and author sources were used for the substantive issues below. Full copyrighted research downloads are not redistributed in this packet. `research-index.json` records acquisition attempts, including failed URLs; the successful replacements below and in the manuscript are authoritative.

## Chapter

| Notes / claim | Evidence and disposition |
| --- | --- |
| Borges | Compared the essay’s ending in Suzanne Jill Levine’s translation, *Selected Non-Fictions* (1999), p.332, via the [scanned essay](https://gwern.net/doc/borges/1947-borges-anewrefutationoftime.pdf). The inherited English mixes wording; preserve it as “adapted translation,” not a newly invented literal quotation. |
| Brownian, Bachelier, Langevin | Einstein’s 1905 diffusion paper, Bachelier’s 1900 paper and Langevin’s 1908 paper/1997 translation establish the bibliography and mathematical context. Free diffusion is a long-time regime; equilibrium fluctuation–dissipation is not a universal relation between human friction and agitation. Potential and particle coupling are explicit. |
| Escape | [Kramers’s original paper](https://www.mit.edu/~kardar/research/seminars/translocation/Kramers1940.pdf), *Physica* 7:284–304, supports the activated high-barrier form; friction and curvature also affect its prefactor. The social analogy is not presented as a measured biological or social law. |
| Purcell | The [lecture text](https://courses.washington.edu/biomechs/Purcell.pdf) gives approximately 0.1 Å coasting in its bacterium example. Scallop restrictions require low inertia and a Newtonian fluid. |
| Anderson | 1958 paper citation checked. A perfect periodic lattice has band structure without resistive scattering from periodicity alone. Quantum localization is not folded into a classical Langevin model. |
| Sen, Simon, Merton, Taleb | Sen’s own capabilities account, Simon’s 1955/1956 papers and Merton’s 1968 paper support the familiar distinctions. Taleb’s book is a conceptual attribution, not evidence that every exposed person becomes antifragile; the qualification remains. Book-level attributions were reviewed, not each book reread. |
| Carroll | Chapter III, [Gutenberg text](https://www.gutenberg.org/cache/epub/19033/pg19033-images.html): half-hour race, drying, prizes from Alice, her own thimble. “Follow the comfits” is this book’s interpretation. Productive pooling is distinguished from disguised depletion. |
| Scarcity | Mani et al. 2013 and the original [2024 scarcity-cue meta-analysis](https://doi.org/10.1525/collabra.122943) checked. The latter concerns limited experimental cues, with inconsistent/small evidence and sensitivity to assumptions; it does not refute every material effect of poverty. The text now presents an influential account, not an established universal cognitive effect. |

## Interlude

| Notes / claim | Evidence and disposition |
| --- | --- |
| One electron | Feynman’s [1965 Nobel lecture, pp.7–8](https://www.feynmanlectures.caltech.edu/info/other/Feynmans_Nobel_Lecture.pdf): Wheeler’s proposal and Feynman’s distinction between that proposal and backward-time positrons. A quantum has no universal spatial size or minimum nonzero energy. |
| Spin/statistics, Gibbs | Pauli 1940 bibliography and the antisymmetric-state argument checked; distinguish wavefunction sign from physical state. Three-dimensional scope leaves room for anyons. Gibbs’s naming joke applies to permutations of an identical gas, not every statistical-mechanical count; different pressures/temperatures introduce other changes. |
| Standard Model, parameters, Wigner | [PDG 2024 tables](https://pdg.lbl.gov/2024/tables/contents_tables.html), including quarks, leptons, bosons and neutrino review, inspected. Chart masses/charges/spins checked; neutrino flavor is not mass; quark schemes matter. Higgs discovery papers’ dates/pages checked. Wigner massive spin/mass versus massless helicity qualified. Observed baryon conservation is not an exact anomaly-free SM law. |
| Anyons | 1997 fractional charge and 2020 statistics papers checked. 2023 processor braiding alone is not the whole evidence: [Iqbal et al. 2024](https://doi.org/10.1038/s41586-023-06934-4) realizes non-Abelian topological order and anyons. Accordingly the vivid assertion that they have been made on processors is retained. These are engineered excitations/defects, not new fundamental particles. |
| Exotics/confinement | LHCb 2015 pentaquark paper and Belle’s 2003 X(3872) chronology distinguish candidates and internal structure. Confining energy grows; the force is not said to grow without limit. Pair production includes antiquarks. |
| Electron and muon magnets | Fan et al. 2023 measurement precision concerns one entry, not every property of matter. [Fermilab 2025 result](https://muon-g-2.fnal.gov/result2025.pdf) and [2025 theory update](https://arxiv.org/abs/2505.21476) compared: agreement on lattice input, unresolved data-driven hadronic comparison. “On that calculation” preserves the crack/arithmetic joke. |
| Neutrinos, CKM, PMNS | PDG neutrino review and [2015 Nobel background](https://www.nobelprize.org/uploads/2017/09/advanced-physicsprize2015.pdf) checked. Two-flavor formula is a vacuum approximation with stated units; solar matter effects and atmospheric discovery are distinguished in notes. CP conservation also occurs at π. T2K 2020 is a hint, not established leptonic CP violation. Nambu’s 2008 share differs from Kobayashi/Maskawa’s. |
| Majorana, KATRIN | Majorana 1937 bibliography and [KATRIN 2025](https://doi.org/10.1126/science.adq9592) checked. The 0.45 eV limit concerns an effective electron-antineutrino mass at 90% confidence; no direct mass is measured. Neutrinoless double beta decay is not two emitted neutrinos cancelling. |
| Quasiparticles, Unruh, pointer, entanglement | Laughlin 1983, Unruh 1976, Zurek 2003 and Van Raamsdonk 2010 support specific established results/models. Limited-energy emergent excitations need not have infinite lifetimes. A uniformly accelerated detector, stable records, and holographic connectedness do not establish the author’s universal minimum-mark ontology or solve unique outcome selection. |
| Dark matter and searches | Rotation curves, Bullet Cluster and Planck sources support the standard model’s inferred unseen matter. No established coupling is not proof of zero coupling. XENONnT/PandaX 2024 are indications of solar-neutrino coherent scattering, not a dark-matter detection or blanket “nothing.” Axion detector prospects are conditional. |
| MOND, a0, DESI, emergent milieu | Milgrom 1983, McGaugh et al. 2016, Verlinde 2017; [DESI DR2 2025](https://arxiv.org/abs/2503.14738). Numerically cH0/(2π) is about 1.04–1.13×10⁻¹⁰ m/s² over H0=67.4–73, close to 1.2×10⁻¹⁰. It is a suggestive scale relation, not a derivation. DESI hints depend on datasets; BAO alone remains compatible with ΛCDM. Volovik/Wen are research footholds, not verification of the book’s unification. |
| Vacuum/unimodular | Weinberg 1989 and Kaloper–Padilla 2014 reviewed for mechanism/limits. The trace-free local equations remove an explicit constant vacuum term but leave an arbitrary effective integration constant. Smallness is not solved by relabeling it. 120 orders is a naive Planck-cutoff estimate. Evolving dark energy rules out constant-only explanations, not a constant plus dynamics. |
| Binding, stellar chemistry | NIST atomic masses supply the plotted 31 points; exact inputs/formula in `binding-energy-data.json`. Ni-62 exceeds Fe-56 slightly. Fusion/fission arrows express trends, not a guarantee for every reaction. Triple-alpha uses a transient Be-8 intermediate. GW170817 supports heavy-element production; [Watson 2019](https://doi.org/10.1038/s41586-019-1676-3) identified strontium in that event, not gold. |
| Thalidomide, Bennu | Eriksson et al. 1995 human interconversion paper; Miller 1953 and Glavin et al. 2025 checked. Bennu’s 14 protein amino acids/five nucleobases are chemistry, not life. Protein function also involves dynamics. |
| Turnover, MHC, anthropogenic mass | Spalding 2005 cell dating, Milo/Phillips reference and Janeway original textbook chapter support uneven turnover and contextual antigen recognition; most nucleated cells, not every cell. Elhacham 2020 compares dry living biomass with human-made material excluding waste; approximate crossing with uncertainty, not an exact universal date. |
| Locke, Reid, Hume, Parfit | Locations and claims reviewed: Locke II.27 added in 1694; Reid III.6’s brave officer; [Hume I.IV.6](https://davidhume.org/texts/t/1/full) bundle passage; Parfit Part III psychological continuity/connectedness. These are philosophical proposals, not established neuroscience. Full books were not reread. |
| Tajfel | 1971 minimal-group paper metadata/mechanism and 1979 theory attribution checked. No assertion that every individual is mechanically determined by group label. |
| Sweeney, Netflix | [Sweeney’s original project](https://dataprivacylab.org/projects/identifiability/) distinguishes estimated 87% uniqueness from demonstrated reidentification; governor linkage is separate. Narayanan–Shmatikov 2008 citation and author account checked. These are auxiliary-data risks, not proof that every anonymized dataset identifies everyone. |
| Simula, authentication, Git | Dahl’s first-person Simula history and [official Git object documentation](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects) checked. Authentication is credential control, not infallible identity proof. Program equality is chosen by rules. Git hashes encoded typed objects; ancestry comes from parent links. Hash collisions remain possible. |

## Limits and follow-through

All bibliography changes are visible in the two incoming-to-adopted diffs and `source-notes.json`. Failed initial download links in the research index are acquisition history, not unresolved citations silently passed off as checked. No current-patient claims or invented autobiography were added. Later-2026 results were not imported into Volume II’s pre-March-2026 diagnosis. The author’s reading is preserved at the boundary of what these sources establish; ledger S045/S046 records the open work. Full book print-layout and grouped bibliography migration remain separate tasks.
''')
(R/'README.md').write_text('''# Rung 13 — Fable adoption, 22 November 2026

Adopted Chapter 13, **The Fragile Arrow — Shards of Reality in a Collective Mirror (MICROSTATE)**, and Interlude 13, **The Objects of Reality — Particles, Persons and Digital Selves (IDENTITY)**. Consult the manuscripts for the exact title block; this packet records the merge rather than serving as a competing draft.

- [Preservation review](PRESERVATION.md), exact prior inputs, old annotations and duplicated trailer.
- [Local changes](REVIEW.md), classified A/B repairs and four small voice recoveries; complete comparisons in `diffs/`.
- [Source audit](SOURCE_AUDIT.md), final source-note inventory and DOI metadata, with the limits of verification stated.
- Three original grayscale figures: a particle/milieu mechanism, Standard Model chart and NIST-derived binding-energy curve. SVG sources are in `assets/`; inspected renderings in `previews/`.
- Reproducible chart data and `scripts/draw_figures.py`; this script can rebuild from the saved numerical subset without downloading NIST again. `scripts/render_figures.py` uses local Chrome. Research full texts are excluded from the repository.
- Structural/Pandoc verification and provenance guards accompany adoption. Canonical outputs are in `manuscripts/volume-2/`; only their two manifest hashes are updated. No publishing configuration changes.

Alice’s comfits test and Bob’s particle-registration/dark-sector wager remain open, with ledger entries S045/S046. Sam’s “Brownian Biography” placeholder remains for his own memories and wording. Neither that future personal rewrite nor a full print-layout pass blocks this authorized merge.
''')
print('Review packet assembled. Local entries:',len(rows))
