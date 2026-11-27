## A Model That Has to Meet the Next Sample

<!-- AI draft, 2026-11-27: computational oncology develops the approved biology-to-technology spine. Selected mechanisms recovered from the incoming Bob; no treatment counterfactual about the author's mother. -->

A cancer diagnosis puts a name on the folder. It doesn't tell us which populations are inside, which ones are expanding, what they depend on, or where the next treatment will drive them. The machinery we have been building through the interludes can help ask those questions. It also brings its own ways of being confidently wrong.

Start with what the machine can see. A pathology slide shows cells, tissue architecture and neighborhoods at a scale a whole-body scan cannot. A scan places lesions in the body and follows changes over time. Sequencing samples molecular differences. Blood counts, symptoms, organ function and treatment history tell us something about the body in which all this is happening. These are different observations, with different dates and blind spots. Putting them into one chat window does not make them agree.

Interlude 11's neural networks can help read them. A **convolutional neural network**, for instance, learns image features from repeated local patterns; a **graph neural network** can represent cells as nodes and their spatial relationships as edges. In Pathomic Fusion, image and cell-graph features were combined with genomic information to predict survival in glioma and kidney-cancer datasets.[^v2-i19-pathomic] Here, "multimodal" has a job: relate what the tissue looks like to molecular information that the picture alone cannot provide. The demonstrated task was prognosis. A model good at forecasting who fares badly has not thereby learned which intervention would make that person fare better.

### The sample is part of the instrument

A liquid biopsy has a geography too. Tumor DNA in blood depends on how much reaches the circulation, survives there and enters the tube. Peritoneal disease can shed little into plasma. Research in gastric cancer has therefore examined tumor DNA in fluid taken closer to the disease, including ascites and peritoneal washings.[^v2-i19-ctdna] Sampling a different compartment can change the question's answer before a sequencer has read a letter. It also changes the burden of obtaining the sample. An abdominal sample is not a blood draw with better manners.

Even a perfect reader cannot find a molecule that never entered its tube. If a target variant has fraction $q$ among the independent informative molecules sampled, and we obtain $N$ of those molecules, an idealized chance of capturing at least one is

$$
P(\text{at least one target})=1-(1-q)^N.
$$

At one target per thousand molecules, a thousand independent draws give about a 63 percent chance of getting any target at all. About three thousand give 95 percent. Sequencing the same originals repeatedly does not create three thousand independent draws. Real assays face additional losses and errors; Figure 19.5 shows only the sampling floor. Chapter 15's observation begins before the readout.

![*Figure 19.5. The tube can be empty of the answer. Idealized sampling probabilities for a target molecule at frequency 0.001, not clinical detection limits or typical blood/peritoneal-fluid yields. A better assay cannot recover an original molecule that was never sampled.*](assets/19-interlude/sampling-floor.svg)

A low mutation burden does not make mutation tracking hopeless. A few distinctive variants can suffice if enough molecules carrying them are present. Other methods read methylation patterns, the chemical marks on DNA, to look for cancer-associated signals and infer likely tissue of origin; their performance varies with cancer type and stage.[^v2-i19-methylation] Imaging can change its target too. **FAPI** tracers bind fibroblast activation protein in activated stroma, and comparative studies have found gastric and peritoneal lesions missed by FDG.[^v2-i19-fapi] Repair and inflammation can also activate fibroblasts. A new window needs its own account of what it sees and what it mistakes for the view.

### Damage can leave a dependency

The phrase **digital twin** has outrun its content and now too often means a slide with a glowing human on it. The useful object here would be a model of a changing population inside a changing habitat, repeatedly corrected by measurements. Its starting point is an estimate, not a census certified by every cell.

Three kinds of information belong together. Which populations might be present, and in what proportions? Which functions do they now depend on? Where are they, and what can reach them? A compact nodule and scattered deposits on a peritoneal surface pose different problems. Neither "tumor volume" nor "one mutation" adequately describes both. The whole body's reserve belongs in the model too: bone marrow, gut, liver, kidneys, immunity and nutrition can constrain the next move as decisively as a cancer pathway.

The dependency question changes how a panel can be read. A gain of function may supply something to inhibit. A loss may make the cell lean harder on what remains. **Synthetic lethality** names a relationship in which either of two disruptions can be tolerated alone, but the combination cannot. Experimental work has found dependencies associated with ARID1A loss, including its relative ARID1B and, in particular settings, EZH2 or ATR.[^v2-i19-aridsl] Some of these routes have reached clinical investigation; none turns every ARID1A alteration into the same prescription. TP53 damage likewise motivates attempts to exploit remaining checkpoint dependencies, but the mutation alone is not a reliable promise that one inhibitor will work.[^v2-i19-p53sl] Read as a list of damage, a panel can close doors. Read as a set of questions about dependencies, it can open an investigation.

A computational model can express those relationships in several ways. Differential equations can track competing populations and drug exposure, extending Chapter 16's dynamics. An agent-based model can let cells occupy neighborhoods, consume resources and respond to local conditions. Learned models can estimate patterns difficult to specify by hand. A graph of pathways is useful only if its arrows mean something: a correlation, an interaction, or a tested intervention are not interchangeable edges.

There should also be a wet half. **Organoids**, cultures grown from patient tissue, can preserve important features of a tumor and allow experimental comparisons of drug response. Studies in metastatic gastrointestinal cancers have compared those responses with patients' outcomes.[^v2-i19-organoid] But the dish selects what will grow in it; ordinary tumor organoids lack much of the vasculature, immune system and surrounding tissue. An organoid can challenge a computer's prediction without becoming a miniature patient entitled to settle the argument. The two incomplete models are useful partly because they fail differently.

### Treatment changes the thing being modeled

The next question is what an intervention will do to the populations and the body that supports them. A promising drug can shrink one clone while making room for another. Resistance may already be present, or emerge through further mutation or a change of state. Sequencing during targeted treatment has found evidence of resistant lineages that existed beforehand.[^v2-i19-preexisting] The treatment changed their opportunity.

Adaptive therapy uses that ecology. **Evolutionary steering** asks a further question: can one pressure make the surviving population more vulnerable to a different pressure? Experiments on collateral sensitivity have explored such changing drug susceptibilities.[^v2-i19-steering] The useful map would show which routes remain available after an intervention, rather than merely the amount of tumor left. Its landscape changes while we use it.

Interlude 11's **reinforcement learning** offers one way to search sequences of actions in a simulation. The reward might combine disease control with limits on toxicity, and the policy would depend on the estimated state. Chapter 18's objection arrives immediately: what got left out of the reward? And Chapter 17's follows it: what can this simulator never show? A policy can become extraordinarily good at treating the imaginary cancer its designers gave it. That achievement deserves congratulations from the imaginary patient.[^v2-i19-rl]

Generative models have another job: propose molecules, proteins or binders that might supply an intervention we do not yet possess. Computational protein design, recognized by the 2024 chemistry Nobel, has made that route much more concrete.[^v2-i19-baker] A generated structure still has to be made, tested, delivered and shown to behave usefully. The model that designs a candidate and the model that chooses when to use a treatment are answering different questions. An LLM may help connect literature, records and tools; fluency does not supply the missing biological dynamics. Quantum simulation, from Interlude 14, may eventually assist particular molecular calculations. It does not remove the need to learn what a changing population does inside a body.

![*Figure 19.6. A model that must answer to the next sample. Measurements constrain competing estimates; computational and experimental comparisons inform a decision; observed consequences reopen the estimate. The body and its reserves remain inside the problem. This is a proposed research architecture, not a reconstruction of a treatment available to the author's mother.*](assets/19-interlude/oncology-loop.svg)

A useful model would state, before the next measurement, what it expects to find. A disagreement would reopen the model rather than make the patient a disappointing data point. It could also propose a measurement: which accessible observation would most clearly distinguish two explanations? An elaborate assay that cannot change the next decision may be less useful than a modest one that can. The right interval depends on the process being followed; "faster" is not a universal synonym for "better," and a result arriving after its decision has expired is not timely merely because the laboratory met its turnaround target.

Interlude 17's distinction between proposal and permission belongs here. So does Interlude 18's separation of a faithful record from a true account. A patient's agreement concerns a proposed action, its uncertainty and its consequences; it cannot be inferred from the optimizer's confidence. Interlude 20 will open up the agent that could coordinate this work. Here the point is what its work would have to remain answerable to.

This degree of individual attention also rests on a commons: other patients' data, shared assays, usable negative results, software and people who maintain them. One patient's measurements cannot establish every parameter of a detailed model. The collective capability has to assemble across laboratories and clinics, as it once assembled across cells. Its opponent here is a lineage consuming the cooperation that sustains it. The treatment's task is to protect the living whole without demanding that the whole become expendable in pursuit of one shrinking number.

<!-- End AI draft, 2026-11-27. -->
