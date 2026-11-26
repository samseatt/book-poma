from pathlib import Path
import re,json
R=Path(__file__).resolve().parents[1];E=json.loads((R/'local-edits.json').read_text())
T={u:(R/'proposed'/f'15-{u}.md').read_text() for u in ['chapter','interlude']}
def change(u,a,b,why='Source verification and scope',kind='A/B'):
 assert T[u].count(a)==1,(u,a[:80],T[u].count(a))
 T[u]=T[u].replace(a,b,1);E.append(dict(unit=u,kind=kind,before=a,after=b,reason=why))
def note(u,k,b):
 m=re.search(r'^\[\^'+re.escape(k)+r'\]:.*$',T[u],re.M)
 if m:change(u,m.group(),f'[^{k}]: {b}')
 else:T[u]+=f'\n[^{k}]: {b}\n'
def link(u,k,label,url):
 m=re.search(r'^\[\^'+re.escape(k)+r'\]:.*$',T[u],re.M);assert m,k
 change(u,m.group(),m.group()+f' [{label}]({url}).')
C='chapter';I='interlude'
note(C,'v2-c15-shannon-epigraph','Claude E. Shannon, “Creative Thinking,” Bell Laboratories, 20 March 1952. The epigraph excerpts the passage on simplification; the ellipsis omits “of one sort or another.” [Transcript hosted by Northeastern University](https://www1.ece.neu.edu/~naderi/Claude%20Shannon.html).')
note(C,'v2-c15-body','These passages revisit the observations and physiological possibilities in Interlude Δ, Body. Low potassium can impair insulin secretion; it does not by itself establish the cause of a glucose reading of 41 mmol/L or exclude other causes. The account does not include a formal observability analysis or a retrospective review of the complete patient record. Patrik Rorsman and Frances M. Ashcroft, [“Pancreatic β-Cell Electrical Activity and Insulin Secretion: Of Mice and Men”](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866358/) (2018), *Physiological Reviews* 98: 117–214. The fuller record-based case study remains optional future work for VitalEdge.')
link(C,'v2-c15-shannon','1949 paper','https://fab.cba.mit.edu/classes/S62.12/docs/Shannon_noise.pdf')
link(C,'v2-c15-meadows','Author’s essay','https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/')
link(C,'v2-c15-gorilla','Authors’ paper','https://www.chabris.com/Simons1999.pdf')
link(C,'v2-c15-edmondson','1996 paper','https://journals.sagepub.com/doi/10.1177/0021886396321001')
link(C,'v2-c15-tucker','Full paper','https://www.utsouthwestern.edu/employees/leadership-programs/leadership-foundations/why-hospitals-dont-learn.pdf')
link(C,'v2-c15-bainbridge','IFAC copy','https://tc.ifac-control.org/4/1/newsletter/ironies-of-automation/view')
link(C,'v2-c15-ntsb','Report','https://www.ntsb.gov/investigations/accidentreports/reports/har1903.pdf')
link(C,'v2-c15-carroll','Chapter IX transcription','https://en.wikisource.org/wiki/Alice%27s_Adventures_in_Wonderland_(1866)/Chapter_9')

note(I,'v2-i15-measurement','The opening uses the ideal projective-measurement account; generalized measurements need not be repeatable or leave the system in an eigenstate, and a photodetector may absorb the photon. A superposition is specified relative to an observable, not to ignorance alone. Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information*, 10th-anniversary edition (2010), chapter 2. The universal measurement–disturbance claim is not Heisenberg’s variance inequality: an eigenstate can be measured without changing that state. Interpretations differ on collapse, as Interlude 14 discusses.')
note(I,'v2-i15-squeezed','M. Tse et al., [“Quantum-Enhanced Advanced LIGO Detectors in the Era of Gravitational-Wave Astronomy”](https://doi.org/10.1103/PhysRevLett.123.231107) (2019), *Physical Review Letters* 123: 231107; Haocun Yu et al., [“Quantum correlations between light and the kilogram-mass mirrors of LIGO”](https://www.nature.com/articles/s41586-020-2420-8) (2020), *Nature* 583: 43–47; D. Ganapathy et al., [“Broadband Quantum Enhancement of the LIGO Detectors with Frequency-Dependent Squeezing”](https://doi.org/10.1103/PhysRevX.13.041021) (2023), *Physical Review X* 13: 041021. The 2020 result beats the standard quantum limit over a frequency band; it does not remove the uncertainty relation.')
link(I,'v2-i15-darwinism','Paper','https://doi.org/10.1038/nphys1202')
change(I,'“Revealing the Emergence of Classicality Using Nitrogen-Vacancy Centers”','“Revealing the Emergence of Classicality Using Nitrogen-Vacancy Centers”') if False else None
link(I,'v2-i15-darwinismexp','Unden et al., accepted manuscript','https://arxiv.org/abs/1809.10456')
link(I,'v2-i15-weak','2011 experiment','https://pubmed.ncbi.nlm.nih.gov/21636767/')
link(I,'v2-i15-sensing','Authors’ review','https://arxiv.org/abs/1611.02427')
link(I,'v2-i15-gum','GUM','https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf')
note(I,'v2-i15-kilogram','The revised SI definitions took effect on 20 May 2019, after the 26th General Conference on Weights and Measures (2018). The International Prototype of the Kilogram was a platinum–iridium cylinder kept at Sèvres. [BIPM, SI Brochure](https://www.bipm.org/en/publications/si-brochure). The optical-second transition remained a conditional future project, with a target of 2030 or later, not an adopted replacement in the book’s March 2026 present: [BIPM, 20 February 2024 roadmap](https://www.bipm.org/en/-/2024-02-20-redefinition-second).')
note(I,'v2-i15-cdc','US Centers for Disease Control and Prevention, [*Pink Book*, chapter 5, “Vaccine Storage and Handling”](https://www.cdc.gov/pinkbook/hcp/table-of-contents/chapter-5-vaccine-storage-and-handling.html) and [“Storage and Handling of Immunobiologics”](https://www.cdc.gov/vaccines/hcp/imz-best-practices/storage-handling-immunobiologics.html) (2024). The 2–8 °C range applies to vaccines licensed for refrigerator storage, not every vaccine. Buffered probes approximate stock temperature more closely than bare air sensors; the logger needs a current calibration certificate. Excursions call for assessment of the affected product and its temperature history, not an automatic conclusion that all stock is ruined. The cabinet settings and traces here are teaching illustrations, not operating instructions.')
note(I,'v2-i15-cgm','Manasi Sinha et al., [“A Comparison of Time Delay in Three Continuous Glucose Monitors for Adolescents and Adults”](https://pmc.ncbi.nlm.nih.gov/articles/PMC5951038/) (2017), *Journal of Diabetes Science and Technology* 11: 1132–1137. Physiological transport, sensing and filtering all contribute; a displayed CGM delay is not solely the blood-to-interstitial delay. Glucose-strip chemistry varies by device.')
link(I,'v2-i15-oximetry','Original study','https://pmc.ncbi.nlm.nih.gov/articles/PMC7808260/')
link(I,'v2-i15-butterworth','Analog Devices tutorial','https://www.analog.com/media/en/training-seminars/tutorials/MT-224.pdf')
link(I,'v2-i15-sr','Paper','https://doi.org/10.1088/0305-4470/14/11/006')
link(I,'v2-i15-crayfish','Original experiment','https://pubmed.ncbi.nlm.nih.gov/8377824/')
link(I,'v2-i15-insoles','Original experiment','https://pubmed.ncbi.nlm.nih.gov/14550702/')
link(I,'v2-i15-dropout','Paper','https://jmlr.org/papers/v15/srivastava14a.html')
note(I,'v2-i15-loop-scope','The diagram uses cooling error e = measured temperature − target, so increasing positive output means more cooling. Practical PID needs actuator limits, anti-windup and derivative filtering; hysteresis is a different control choice. Automated insulin delivery also uses model-predictive and other control methods. An RTOS provides scheduling mechanisms, not proof that an entire application meets its deadlines. See [FreeRTOS task priorities](https://www.freertos.org/Documentation/02-Kernel/02-Kernel-features/01-Tasks-and-co-routines/03-Task-priorities) and NIST, [*Guide to Operational Technology (OT) Security*, SP 800-82r3](https://www.nist.gov/publications/guide-operational-technology-ot-security) (2023), for the broader timing, reliability and safety setting.')
note(I,'v2-i15-count','IoT Analytics’ [September 2024 market update](https://iot-analytics.com/number-of-connected-iot-devices-2024/) projected 18.8 billion connected IoT devices by year end. This is a dated market estimate, dependent on how devices are counted, not a live census.')
note(I,'v2-i15-matter','Connectivity Standards Alliance, Matter 1.0 release (October 2022); [Matter 1.1 core specification](https://csa-iot.org/wp-content/uploads/2023/05/22-27349-002_matter-1-1-core-specification.pdf) (May 2023). Thread, Wi-Fi and Ethernet carry Matter’s IP traffic; Bluetooth Low Energy commonly assists commissioning. Thread’s [2022 Border Router white paper](https://www.threadgroup.org/Portals/0/documents/support/ThreadBorderRouterWhitePaper_07192022_4001_1.pdf) distinguishes routing devices from sleepy end devices. Matter does not make every Zigbee device natively interoperable; bridges may be needed.')
note(I,'v2-i15-mqtt','MQTT was designed in 1999 by Andy Stanford-Clark and Arlen Nipper for telemetry over constrained links. [OASIS, *MQTT Version 5.0*](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html) (7 March 2019), especially QoS delivery and Will messages. QoS 2 governs MQTT delivery between sender and receiver, not a physical action or an entire multi-hop application. An unexpected loss may be detected only after a keep-alive timeout, and a configured Will Delay can postpone publication further. The example payload is readable notation, not a prescribed MQTT wire format.')
link(I,'v2-i15-mirai','USENIX paper','https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis')
note(I,'v2-i15-sidewalk','Waterfront Toronto, [statement of 7 May 2020](https://www.waterfrontoronto.ca/news/statement-waterfront-toronto-board-chair-stephen-diamond-0), and its [2019–2020 annual report](https://www.waterfrontoronto.ca/sites/default/files/documents/waterfront-toronto-integrated-annual-report-2019-20.pdf). Sidewalk Labs cited the economic uncertainty caused by COVID-19; privacy and governance were substantial controversies, not a proven single cause of withdrawal.')
link(I,'v2-i15-pi','Manufacturer documentation','https://www.raspberrypi.com/documentation/computers/raspberry-pi.html')
note(I,'v2-i15-tinytrain','Ji Lin, Ligeng Zhu, Wei-Ming Chen, Wei-Chen Wang, Chuang Gan and Song Han, [“On-Device Training Under 256KB Memory”](https://arxiv.org/abs/2206.15472) (NeurIPS 2022). The demonstrated platform used 256 KB SRAM and 1 MB flash. Quantization-aware scaling, sparse updates and a tiny training engine enable fine-tuning pretrained convolutional models. Compile-time preparation reduces runtime overhead; it does not perform the later, data-dependent learning in advance.')
note(I,'v2-i15-jetson','Yuedong Yang, Hung-Yueh Chiang, Guihong Li, Diana Marculescu and Radu Marculescu, [“Cache and Reuse: Rethinking the Efficiency of On-device Transfer Learning”](https://openaccess.thecvf.com/content/CVPR2024W/ECV24/papers/Yang_Cache_and_Reuse_Rethinking_the_Efficiency_of_On-device_Transfer_Learning_CVPRW_2024_paper.pdf) (2024), *CVPR Workshops*: 8040–8049. The authors cache outputs of frozen layers to accelerate transfer learning, including experiments on Jetson Orin NX. This is evidence for constrained local fine-tuning, not arbitrary frontier-model training at the edge.')
link(I,'v2-i15-enaqt','Trapped-ion demonstration (2018)','https://doi.org/10.1103/PhysRevX.8.011038')
link(I,'v2-i15-dp','Authors’ paper','https://www.microsoft.com/en-us/research/publication/calibrating-noise-to-sensitivity-in-private-data-analysis/')
link(I,'v2-i15-penney','Journal issue','https://btlj.org/data/articles2016/vol31/31_1/BTLJ%2031_1%20-%20Complete%20Issue.pdf')

change(I,'A quarter century later, it does.','A quarter century later, much of that world is connected.','Repair missing pronoun antecedent.','A')
change(I,'what every measurement is made of, at any size.','how a measurement becomes a shared fact, at any size.','Three-stage sharing is not required for every private measurement.','B')

figs=[(C,'evidence-failures','optional','Figure 15.1. A missing observation, a damaged record and disregarded evidence need different repairs. They can occur together.'),
 (I,'accuracy-and-precision','Four targets','Figure 15.2. Repeatability and accuracy are different promises. The broad centered cluster is unbiased in its average, not accurate in every reading.'),
 (I,'sampling-and-aliasing','Sampling and aliasing','Figure 15.3. The upper curves have identical values at every sampled instant. Below, four-hour sampling misses an entire two-hour excursion. Both are constructed examples, not recorded measurements.'),
 (I,'feedback-control','A feedback control loop','Figure 15.4. For cooling, a positive temperature error asks for more cooling. The sensor closes the loop; its noise and delay enter the decision. Thick arrows mark physical action, thin arrows information.'),
 (I,'connected-cabinet','The connected cabinet installation','Figure 15.5. Local cooling, monitoring, logs and alarms survive the loss of the internet link, provided their own power and hardware remain available. Commands return through the same network under separate authority checks.'),
 (I,'requested-reported-measured','Three traces','Figure 15.6. Asked, accepted and measured are different states. These illustrative traces shade the open-door interval; even normal cooling cycles do not equal the requested setpoint. The plotted measurement is air temperature, not the separate buffered stock proxy.')]
for u,stem,needle,caption in figs:
 comments=re.findall(r'<!--.*?-->',T[u],re.S);matches=[c for c in comments if c.startswith('<!-- DIAGRAM') and needle in c];assert len(matches)==1,(stem,matches)
 marker=matches[0];suffix=f'\n\n![{caption.split(". ",1)[1]}](assets/15-{u}/{stem}.svg)\n\n*{caption}*'
 change(u,marker,marker+suffix,'Fulfilled diagram request; original marker retained.','figure')
for u in T:
 (R/'proposed'/f'15-{u}.md').write_text(T[u])
(R/'local-edits.json').write_text(json.dumps(E,ensure_ascii=False,indent=2)+'\n')
print('Added verified references, three scope notes and six figure links.')
