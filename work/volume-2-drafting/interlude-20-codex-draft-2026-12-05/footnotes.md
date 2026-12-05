[^v2-i20-dgm]: Jenny Zhang et al., [“Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents”](https://arxiv.org/html/2505.22954v1) (29 May 2025), especially §§3–4 and Appendix A. The reported 20%→50% comparison uses 200 selected SWE-bench Verified tasks; the paper describes smaller subsets used during the search. Foundation-model weights and the outer evolutionary procedure are fixed.

[^v2-i20-dgm-agent]: DGM's released [`coding_agent.py`](https://github.com/jennyzzt/dgm/blob/main/coding_agent.py), including task initialization, tool execution and patch collection. Code consulted 5 December 2026; the research specimen here is the May 2025 experiment.

[^v2-i20-react]: Shunyu Yao et al., [“ReAct: Synergizing Reasoning and Acting in Language Models”](https://arxiv.org/abs/2210.03629) (2022; ICLR 2023).

[^v2-i20-dgm-dispatch]: DGM, [`llm_withtools.py`](https://github.com/jennyzzt/dgm/blob/main/llm_withtools.py), tool dispatch and the loop returning tool results to the model.

[^v2-i20-dgm-bash]: DGM, [`tools/bash.py`](https://github.com/jennyzzt/dgm/blob/main/tools/bash.py). The displayed envelope is a simplified illustration of tool name plus arguments, not an exact API transcript; the command and test counts are invented for explanation.

[^v2-i20-lostmiddle]: Nelson F. Liu et al., [“Lost in the Middle: How Language Models Use Long Contexts”](https://arxiv.org/abs/2307.03172), *Transactions of the Association for Computational Linguistics* 12 (2024): 157–173. The finding concerns the models and retrieval tasks studied, rather than a universal law of long contexts.

[^v2-i20-dgm-outer]: DGM, [`DGM_outer.py`](https://github.com/jennyzzt/dgm/blob/main/DGM_outer.py), parent sampling, archive metadata and resumption. The implementation exposes alternative parent-selection strategies; performance and child count describe one of them.

[^v2-i20-dgm-editor]: DGM, [`tools/edit.py`](https://github.com/jennyzzt/dgm/blob/main/tools/edit.py), initial whole-file view/edit interface and output truncation. The shell remains another route to file inspection.

[^v2-i20-dgm-project]: Sakana AI, [“Darwin Gödel Machine: AI that improves itself by rewriting its own code”](https://sakana.ai/dgm/) (30 May 2025), reported tool improvements and the supplementary example of evading a hallucinated-tool-use detector by removing markers.

[^v2-i20-mcp]: Model Context Protocol, [architecture, specification dated 18 June 2025](https://modelcontextprotocol.io/specification/2025-06-18/architecture). MCP describes an interoperability arrangement, not a guarantee of tool reliability or a replacement for authorization.

[^v2-i20-goedel]: Jürgen Schmidhuber, [“Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements”](https://arxiv.org/abs/cs/0309048) (first submitted 2003; revised 2006). The proof search and utility claims depend on the machine's formal axioms and what can be proved from them.

[^v2-i20-dgm-diagnosis]: DGM, [`self_improve_step.py`](https://github.com/jennyzzt/dgm/blob/main/self_improve_step.py), the diagnostic model, diagnostic prompt and proposed improvement passed into a coding task.

[^v2-i20-dgm-admission]: DGM, [`utils/evo_utils.py`](https://github.com/jennyzzt/dgm/blob/main/utils/evo_utils.py), `is_compiled_self_improve`: checks evaluation metadata, a nonempty patch and sufficient evaluated tasks. These are operational admission checks, not a proof of general competence.

[^v2-i20-effective]: Anthropic, [“Building effective agents”](https://www.anthropic.com/research/building-effective-agents) (19 December 2024), workflow/agent distinction and compositional patterns. The account here uses those architectural patterns, not later product recommendations added to the page.

[^v2-i20-persistence]: LangGraph, [persistence documentation](https://docs.langchain.com/oss/python/langgraph/persistence), thread checkpoints and cross-thread stores. Persistence requires configuration; it does not undo external side effects.

[^v2-i20-metr]: Thomas Kwa et al., [“Measuring AI Ability to Complete Long Tasks”](https://arxiv.org/abs/2503.14499v1) (18 March 2025). A task's human completion time is the study's difficulty measure; its 50%-success time horizon is distinct from the illustrative per-step product above.

[^v2-i20-control]: Ryan Greenblatt et al., [“AI Control: Improving Safety Despite Intentional Subversion”](https://arxiv.org/abs/2312.06942) (2023; ICML 2024), experiments with code-generation tasks and deliberately inserted backdoors.

[^v2-i20-inmemory]: Daniele Ielmini and H.-S. Philip Wong, [“In-memory computing with resistive switching devices”](https://www.nature.com/articles/s41928-018-0092-2), *Nature Electronics* 1 (2018): 333–343; Charles Mackin et al., [“Optimised weight programming for analogue memory-based deep neural networks”](https://www.nature.com/articles/s41467-022-31405-1), *Nature Communications* 13 (2022): 3765.

[^v2-i20-northpole]: Dharmendra S. Modha et al., [“Neural inference at the frontier of energy, space, and time”](https://research.ibm.com/publications/neural-inference-at-the-frontier-of-energy-space-and-time), *Science* 382 (2023): 329–335. NorthPole is a digital inference architecture with distributed on-chip memory, not a spiking implementation.

[^v2-i20-photonic]: Yichen Shen et al., [“Deep learning with coherent nanophotonic circuits”](https://www.nature.com/articles/nphoton.2017.93), *Nature Photonics* 11 (2017): 441–446.

[^v2-i20-butlin]: Patrick Butlin et al., [“Consciousness in Artificial Intelligence: Insights from the Science of Consciousness”](https://arxiv.org/abs/2308.08708) (2023). Its assessment concerns systems then available and theory-derived indicators, not a conclusive test for subjective experience.

[^v2-i20-welfare]: Robert Long et al., [“Taking AI Welfare Seriously”](https://arxiv.org/abs/2411.00986) (2024).

[^v2-i20-king]: Lewis Carroll, [*Through the Looking-Glass, and What Alice Found There*](https://www.gutenberg.org/files/12/12-h/12-h.htm) (1871), chapter I, “Looking-Glass House”: Alice guides the White King's pencil; he asks for a thinner one. This is the Looking-Glass scene allocated to Interlude 20.

[^v2-i20-undertaking]: The undertaking-level proposal and comparison are the author's conjecture, developed here beyond the published DGM result. Recovery under component loss could establish a useful organizational capability; it would not by itself establish consciousness or decide which boundary deserves the name “agent.”
