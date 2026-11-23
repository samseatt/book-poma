from pathlib import Path
import re,json
R=Path(__file__).resolve().parents[1]
c=(R/'proposed/13-chapter.md').read_text();i=(R/'proposed/13-interlude.md').read_text()
def replace_note(t,key,body):
 pat=rf'^\[\^{re.escape(key)}\]:.*$'
 if re.search(pat,t,re.M):return re.sub(pat,lambda m:f'[^{key}]: {body}',t,flags=re.M)
 return t.rstrip()+f'\n\n[^{key}]: {body}\n'
def note_append(t,key,body):
 pat=rf'^(\[\^{re.escape(key)}\]:.*)$';assert re.search(pat,t,re.M),key
 return re.sub(pat,lambda m:m.group(1)+' '+body,t,flags=re.M)
# Link already identified primary works; preserve original note wording except verified corrections below.
links={
'v2-c13-brownian':[('Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen','10.1002/andp.19053220806')],
'v2-c13-purcell':[('Life at Low Reynolds Number','10.1119/1.10903')],
'v2-c13-anderson':[('Absence of Diffusion in Certain Random Lattices','10.1103/PhysRev.109.1492')],
'v2-c13-simon':[('A Behavioral Model of Rational Choice','10.2307/1884852'),('Rational choice and the structure of the environment','10.1037/h0042769')],
'v2-c13-merton':[('The Matthew Effect in Science','10.1126/science.159.3810.56')],
'v2-c13-bachelier':[('Théorie de la spéculation','10.24033/asens.476')],
'v2-c13-langevin':[('Brownian motion in a field of force and the diffusion model of chemical reactions','10.1016/S0031-8914(40)90098-2')],
'v2-i13-spinstats':[('The Connection Between Spin and Statistics','10.1103/PhysRev.58.716')],
'v2-i13-pmns':[('Constraint on the matter–antimatter symmetry-violating phase in neutrino oscillations','10.1038/s41586-020-2177-0')],
'v2-i13-kilonova':[('GW170817: Observation of Gravitational Waves from a Binary Neutron Star Inspiral','10.1103/PhysRevLett.119.161101')],
'v2-i13-bennu':[('A Production of Amino Acids under Possible Primitive Earth Conditions','10.1126/science.117.3046.528'),('Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu','10.1038/s41550-024-02472-9')],
'v2-i13-anthropomass':[('Global human-made mass exceeds all living biomass','10.1038/s41586-020-3010-5')],
'v2-i13-tajfel':[('Social categorization and intergroup behaviour','10.1002/ejsp.2420010202')],
'v2-i13-netflix':[('Robust De-anonymization of Large Sparse Datasets','10.1109/SP.2008.33')],
'v2-i13-unruh':[('Notes on black-hole evaporation','10.1103/PhysRevD.14.870')],
'v2-i13-pointer':[('Decoherence, einselection, and the quantum origins of the classical','10.1103/RevModPhys.75.715')],
'v2-i13-vanraamsdonk':[('Building up spacetime with quantum entanglement','10.1007/s10714-010-1034-0')],
'v2-i13-anyons':[('Fractional statistics in anyon collisions','10.1126/science.aaz5601'),('Direct observation of anyonic braiding statistics','10.1038/s41567-020-1019-1'),('Direct observation of a fractional charge','10.1038/38241'),('Non-Abelian braiding of graph vertices in a superconducting processor','10.1038/s41586-023-05954-4')],
'v2-i13-wigner':[('On Unitary Representations of the Inhomogeneous Lorentz Group','10.2307/1968551')],
'v2-i13-exotics':[('Observation of J/ψp Resonances Consistent with Pentaquark States in Λb → J/ψK⁻p Decays','10.1103/PhysRevLett.115.072001')],
'v2-i13-gfactor':[('Measurement of the Electron Magnetic Moment','10.1103/PhysRevLett.130.071801')],
'v2-i13-majorana':[("Teoria simmetrica dell'elettrone e del positrone",'10.1007/BF02961314')],
'v2-i13-katrin':[('Direct neutrino-mass measurement based on 259 days of KATRIN data','10.1126/science.adq9592')],
'v2-i13-quasi':[('Anomalous Quantum Hall Effect: An Incompressible Quantum Fluid with Fractionally Charged Excitations','10.1103/PhysRevLett.50.1395')],
'v2-i13-darkmatter':[('Rotation of the Andromeda Nebula from a Spectroscopic Survey of Emission Regions','10.1086/150317'),('A Direct Empirical Proof of the Existence of Dark Matter','10.1086/508162'),('Planck 2018 results. VI. Cosmological parameters','10.1051/0004-6361/201833910')],
'v2-i13-axion':[('CP Conservation in the Presence of Pseudoparticles','10.1103/PhysRevLett.38.1440')],
'v2-i13-mond':[('A modification of the Newtonian dynamics as a possible alternative to the hidden mass hypothesis','10.1086/161130'),('Radial Acceleration Relation in Rotationally Supported Galaxies','10.1103/PhysRevLett.117.201101')],
'v2-i13-a0':[('Emergent Gravity and the Dark Universe','10.21468/SciPostPhys.2.3.016')],
'v2-i13-unimodular':[('The cosmological constant problem','10.1103/RevModPhys.61.1'),('Sequestering the Standard Model Vacuum Energy','10.1103/PhysRevLett.112.091304')]
}
for key,ls in links.items():
 t=c if '-c13-' in key else i
 for title,doi in ls:
  pat=rf'(^\[\^{re.escape(key)}\]:.*)';m=re.search(pat,t,re.M);assert m,key
  body=m.group(1)
  # Case-insensitive match for incoming capitalisation.
  body,n=re.subn(re.escape(title),lambda mm:f'[{mm.group()}](https://doi.org/{doi})',body,count=1,flags=re.I);assert n,(key,title)
  t=t[:m.start()]+body+t[m.end():]
 if '-c13-' in key:c=t
 else:i=t
c=replace_note(c,'v2-c13-borges','Jorge Luis Borges, “A New Refutation of Time” (1944–47), concluding paragraph. The epigraph retains an adapted English wording; compare the Suzanne Jill Levine translation in *Selected Non-Fictions*, ed. Eliot Weinberger (1999), p. 332, [scanned essay](https://gwern.net/doc/borges/1947-borges-anewrefutationoftime.pdf).')
c=note_append(c,'v2-c13-brownian','Here x is displacement from the starting point and D is the diffusion coefficient. The formula describes free, unbiased diffusion after the short inertial regime, not every lag time or a particle confined in a well.')
c=note_append(c,'v2-c13-purcell','The coasting estimate is about 0.1 ångström for his example bacterium. The scallop theorem assumes negligible inertia and a Newtonian fluid; the Aristotle line is an analogy about that limit, not a replacement for Newtonian mechanics. [Lecture text](https://courses.washington.edu/biomechs/Purcell.pdf).')
c=note_append(c,'v2-c13-langevin','An English translation appears in [*American Journal of Physics* 65 (1997): 1079–1081](https://doi.org/10.1119/1.18725). The displayed equation includes an added potential; thermal white noise obeys ⟨ξ(t)ξ(t′)⟩ = 2γkBTδ(t−t′). The escape expression gives the leading high-barrier dependence; friction and well shape also enter the prefactor. None of these equilibrium relations is a law of human behavior.')
c=note_append(c,'v2-c13-sen','See also Sen’s own [account of capabilities and enabling conditions](https://www.ikedacenter.org/resources/amartya-sen-shares-his-theory-development-freedom).')
c=note_append(c,'v2-c13-carroll','[Chapter III](https://www.gutenberg.org/cache/epub/19033/pg19033-images.html): approximately half an hour of running dries the creatures; Alice supplies the comfits and receives her own thimble. The diagnosis of compensatory rewards is this book’s reading, not a claim about Carroll’s intention.')
c=note_append(c,'v2-c13-scarcity','See Anandi Mani et al., [“Poverty Impedes Cognitive Function”](https://doi.org/10.1126/science.1238041), *Science* 341 (2013): 976–980. The broader account should not be read as a settled universal effect: Peter Szecsi and Barnabas Szaszi’s [2024 meta-analysis of financial-scarcity cues](https://doi.org/10.1525/collabra.122943) found limited and inconsistent evidence, with a small overall estimate. This narrows the cognitive claim; it does not make the material cost of having no buffer disappear.')
c=replace_note(c,'v2-c13-comfits','The proposed test is not whether members finance a collective: insurance, cooperatives and public services can turn pooled contributions into genuinely new capacity. It is whether a ritual presents the return of depleted private reserves as advancement while leaving the conditions that depleted them intact. That needs a comparison of net capacity, its distribution and later options, not merely a count of prizes or changing ranks.')
# Small main correction to align with the newly checked scarcity evidence.
c=c.replace('Research on scarcity suggests that a shortage of money or time can also consume mental bandwidth:', 'One influential account of scarcity is that a shortage of money or time can also consume mental bandwidth:')
i=note_append(i,'v2-i13-oneelectron','[Lecture text, pp. 7–8](https://www.feynmanlectures.caltech.edu/info/other/Feynmans_Nobel_Lecture.pdf). Identical intrinsic properties do not require identical positions, momenta or spin states. A field quantum has no universal spatial size or minimum nonzero energy; a photon’s energy depends on its mode.')
i=replace_note(i,'v2-i13-gibbs','J. Willard Gibbs, *Elementary Principles in Statistical Mechanics* (1902), chapter XV. Counting permutations of identical gas particles as separate physical arrangements introduces the spurious mixing term; this is the setting of the naming joke. Other systems can have distinguishable sites or constituents, and Gibbs’s paradox also concerns which distinctions an experiment can operationally resolve.')
i=replace_note(i,'v2-i13-sm','ATLAS Collaboration, [“Observation of a new particle in the search for the Standard Model Higgs boson…”](https://doi.org/10.1016/j.physletb.2012.08.020), *Physics Letters B* 716 (2012): 1–29; CMS Collaboration, [“Observation of a new boson at a mass of 125 GeV…”](https://doi.org/10.1016/j.physletb.2012.08.021), 30–61. The figure uses rounded [PDG 2024 summary tables](https://pdg.lbl.gov/2024/tables/contents_tables.html). The minimal Standard Model leaves neutrinos massless; their observed masses require an extension. Quark masses require a scheme and scale, not the weighing of isolated quarks. Baryon number is conserved in observed reactions, but electroweak anomalies mean it is not an exact conservation law of every process admitted by the Standard Model.')
i=note_append(i,'v2-i13-neutrinos','[Nobel scientific background](https://www.nobelprize.org/uploads/2017/09/advanced-physicsprize2015.pdf); [PDG, neutrino masses and oscillations](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-neutrino-mixing.pdf). The displayed formula uses a two-flavor vacuum approximation and the conventional units with c = 1. Solar-neutrino conversion also involves matter effects; Super-Kamiokande’s decisive 1998 result concerned atmospheric neutrinos, while SNO tested the total solar flux.')
i=note_append(i,'v2-i13-ckm','[Prize citation](https://www.kva.se/en/news/nobelpriset-i-fysik-2008-2/). Nambu’s half recognized spontaneous symmetry breaking; Kobayashi and Maskawa’s half recognized the origin of broken symmetry predicting at least three quark families. T violation is not by itself the thermodynamic arrow, as Interlude 12 distinguishes.')
i=i.replace('Check current results before print.','The 2020 result favored CP violation but did not establish it. A Dirac phase of either 0 or π is CP-conserving; matter can also make neutrino and antineutrino propagation differ. Low-energy CP violation would not by itself prove leptogenesis. This account stays within the book’s pre-March-2026 diagnostic frame.')
i=note_append(i,'v2-i13-kilonova','Kasen et al.’s paper is [“Origin of the heavy elements in binary neutron-star mergers from a gravitational-wave event”](https://doi.org/10.1038/nature24453). The specific strontium identification in the 2017 event is D. Watson et al., [*Nature* 574 (2019): 497–500](https://doi.org/10.1038/s41586-019-1676-3); gold itself was not spectroscopically identified. Some light nuclei, especially lithium, beryllium and boron, also arise through cosmic-ray spallation.')
i=note_append(i,'v2-i13-thalidomide','T. Eriksson et al., [“Stereospecific determination, chiral inversion in vitro and pharmacokinetics in humans of the enantiomers of thalidomide”](https://pubmed.ncbi.nlm.nih.gov/7702998/) (1995), reports rapid interconversion in human volunteers.')
i=i.replace('*Nature Astronomy*. Check the details of the Bennu findings before print.', '*Nature Astronomy* 9: 199–210. The sample contained 14 of the 20 protein amino acids and all five canonical nucleobases; this is prebiotic chemistry, not evidence of life. Miller’s experiment began in 1952 and was published in 1953.')
i=replace_note(i,'v2-i13-turnover','Kirsty L. Spalding et al., [“Retrospective Birth Dating of Cells in Humans”](https://doi.org/10.1016/j.cell.2005.04.028), *Cell* 122 (2005): 133–143; Ron Milo and Rob Phillips, [*Cell Biology by the Numbers*](https://book.bionumbers.org/how-quickly-do-different-cells-in-the-body-replace-themselves/) (2016). Cell populations turn over at very different rates; these are approximate population scales, not a claim that every cell or every molecule is replaced on schedule.')
i=note_append(i,'v2-i13-anthropomass','The comparison is with living biomass on a dry-mass basis and excludes waste from the main anthropogenic-mass estimate; the crossing was estimated around 2020, with uncertainty of several years.')
i=note_append(i,'v2-i13-locke','Locke’s chapter 27 was added in 1694: [text in modernized spelling](https://www.earlymoderntexts.com/assets/pdfs/locke1690book2.pdf). Reid’s objection is in essay III, chapter 6; memory continuity is not the only interpretation of Locke’s consciousness criterion.')
i=note_append(i,'v2-i13-hume','The quoted phrase is in section “Of personal identity”; Hume presents the bundle account and later acknowledges difficulties with it in the *Appendix*.')
i=note_append(i,'v2-i13-parfit','Part III, especially the distinction between continuity and connectedness. [Author’s text, “What We Believe Ourselves to Be”](https://people.brandeis.edu/~teuber/Parfit%2C%20What%20We%20Believe%20Ourselves%20To%20Be.pdf).')
i=note_append(i,'v2-i13-sweeney','[Author’s project page](https://dataprivacylab.org/projects/identifiability/). The 87% figure is an estimate of likely demographic uniqueness from 1990 census data, not a claim that 87% of people were actually re-identified. Linking Governor William Weld’s records is a separate demonstration.')
i=note_append(i,'v2-i13-simula','Dahl’s own [“The Birth of Object Orientation: the Simula Languages”](https://ethw-images.s3.us-east-va.perf.cloud.ovh.us/ieee/d/d6/Dahl2001.pdf) (2001). An instance’s analogy to a field excitation concerns a shared type, not quantum indistinguishability: program objects generally have separate identities.')
i=note_append(i,'v2-i13-git','[Official Git documentation, “Git Objects”](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects). Hash input includes an object-type/length header; a commit includes its tree, parents and metadata. Those parent links preserve ancestry. A content hash alone supplies no history, and collisions are mathematically possible.')
i=note_append(i,'v2-i13-unruh','The textbook result compares an ideal uniformly accelerated detector in the Minkowski vacuum with an inertial detector. It is observer-dependence of the particle description, not dependence on a human mind, and it supplies no universal minimum size for a recorded mark.')
i=note_append(i,'v2-i13-pointer','Decoherence explains suppression of interference and stability of pointer records; by itself it does not select a unique outcome or resolve every interpretation of measurement.')
i=note_append(i,'v2-i13-vanraamsdonk','The construction concerns particular holographic models. It motivates the relational stage; it does not establish the subsequent particle-registration conjecture.')
i=note_append(i,'v2-i13-exotics','“Fours and fives” count quarks and antiquarks together, not four or five quarks with no antiparticles.')
i=note_append(i,'v2-i13-parameters','[PDG 2024](https://pdg.lbl.gov/2024/). The usual extension with three massive Dirac neutrinos adds seven parameters; a Majorana treatment adds further phases. A neutrino flavor is a superposition, so its chart entry cannot be a single mass eigenvalue.')
i=i.replace('arXiv:2505.21476,','[arXiv:2505.21476](https://arxiv.org/abs/2505.21476),')
i=note_append(i,'v2-i13-muon','The experimental report is [the collaboration’s final 2025 result](https://muon-g-2.fnal.gov/result2025.pdf). Its agreement with the 2025 lattice-based prediction does not settle the conflicting hadronic inputs.')
i=note_append(i,'v2-i13-katrin','KATRIN bounds an effective electron-antineutrino mass, a weighted combination of mass eigenvalues, not the mass of a flavor treated as one eigenstate.')
i=replace_note(i,'v2-i13-xenon','XENON Collaboration, [*Physical Review Letters* 133 (2024): 191002](https://doi.org/10.1103/PhysRevLett.133.191002); PandaX Collaboration, [133: 191001](https://doi.org/10.1103/PhysRevLett.133.191001). Both reported first indications of solar-neutrino coherent scattering in xenon, below discovery-level significance. Dark-matter exclusions constrain specified masses and couplings; they are not exclusions of every possible dark particle.')
i=i.replace('arXiv:2503.14738.','[arXiv:2503.14738](https://arxiv.org/abs/2503.14738), subsequently *Physical Review D* 112: 083515.')
i=replace_note(i,'v2-i13-a0','The acceleration scale is about 1.2 × 10⁻¹⁰ m/s². For H₀ = 67.4–73 km/s/Mpc, cH₀/(2π) is about 1.04–1.13 × 10⁻¹⁰ m/s²: a suggestive proximity, not an equality derived from a theory. Erik P. Verlinde, [“Emergent Gravity and the Dark Universe”](https://doi.org/10.21468/SciPostPhys.2.3.016), *SciPost Physics* 2 (2017): 016, proposes a cosmological connection; it is not a complete replacement fitting all dark-matter evidence. Galaxy-formation explanations of acceleration relations within particle-dark-matter models remain active research.')
i=note_append(i,'v2-i13-unimodular','Classically, the trace-free theory can reproduce general relativity with an arbitrary effective cosmological constant: moving it to an integration constant does not calculate why it is small. The 120-order mismatch refers to a naive Planck-scale cutoff estimate, not a unique measured prediction. Evolving dark energy would rule out a constant-only explanation, not exclude a constant contribution alongside a dynamical one.')
i=replace_note(i,'v2-i13-registration','“Smallest mark” is the author’s proposed ontology, not a result of field theory. Detector thresholds and localization depend on the interaction; neither identical particle properties, decoherence nor the Unruh effect supplies a universal mark size. The proposal needs to recover ordinary scattering and particle statistics while making some distinction from existing field theory. A detected dark particle would challenge the stage-only account of the dark sector, not by itself refute all emergent-particle theories.')
i=replace_note(i,'v2-i13-binding','The figure is calculated from [NIST atomic isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&all=all&ascii=ascii2&isotype=all), using B/A ≈ [Z m(¹H) + (A−Z)mₙ − m(atom)]c²/A. Electronic binding corrections are negligible at this figure’s precision. Selected isotope points are joined only as a guide; nickel-62 is slightly higher than iron-56. A free neutron’s roughly fifteen minutes is its mean lifetime, not its half-life.')
i=replace_note(i,'v2-i13-mhc','Charles A. Janeway Jr. et al., [*Immunobiology*, “Antigen recognition by T cells”](https://www.ncbi.nlm.nih.gov/sites/books/NBK27098/) (2001). MHC class I is expressed by most nucleated cells, not mature red blood cells. Recognition depends on peptide, MHC, immune-cell education and context, not on a simple test of foreignness alone.')
i=i.replace('Your body is, among other things, an identity-checking system','Your body is, among other things, an identity-checking system',1)
i=i.replace('and why transplanted organs must be matched.','and why transplanted organs must be matched.[^v2-i13-mhc]',1)
# Figure placements; retain the original requests as protected editorial history.
marker='<!-- End AI draft 2026-11-13. -->\n\nThree lessons follow.'
assert marker in c
c=c.replace(marker,'<!-- End AI draft 2026-11-13. -->\n\n![A classical Brownian particle in a double-well potential, with the terms controlling its motion.](assets/13-chapter/particle-and-milieu.svg)\n\n*Figure 13.1. The particle and its milieu. Drag, landscape and noise shape a trajectory; the same fluid both resists motion and supplies thermal kicks. This physical model is the chapter’s analogy, not a calculation of anyone’s life.*\n\nThree lessons follow.',1)
for name,title,caption in [
 ('standard-model','The Standard Model chart','*Figure I13.1. The same short list of properties recurs across three generations. Neutrino flavor states mix masses; the diagram does not assign a fictitious definite mass to each flavor. Rounded values follow the PDG conventions.[^v2-i13-sm]*'),
 ('binding-energy','The curve of binding energy','*Figure I13.2. Binding energy per nucleon for selected nuclei. Helium-4’s local peak is visible on the expanded light-nuclei panel; the broad maximum lies near iron and nickel. Fusion and fission release energy when their actual products are more tightly bound overall.[^v2-i13-binding]*')]:
 pat=rf'(<!-- DIAGRAM \(greyscale\): {re.escape(title)}.*?-->)'
 m=re.search(pat,i,re.S);assert m,title
 i=i[:m.end()]+f'\n\n![{title}.](assets/13-interlude/{name}.svg)\n\n{caption}'+i[m.end():]
# Audit comments supplement rather than erase original verification/provenance comments.
for unit,t in [('chapter',c),('interlude',i)]:
 t=t.replace('<!-- SOURCE NOTES: verify each before print. -->','<!-- SOURCE NOTES: verify each before print. -->\n<!-- Source review completed 2026-11-22; evidence and qualifications in work/volume-2-drafting/pair-13-fable-adoption-2026-11-22/SOURCE_AUDIT.md. Original request retained as provenance. -->')
 (R/'proposed'/f'13-{unit}.md').write_text(t)
print('Notes and figure links ready')
