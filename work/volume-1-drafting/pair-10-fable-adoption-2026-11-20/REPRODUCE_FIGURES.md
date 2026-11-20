# Reproducing the two numerical illustrations

Run `python3 reproduce_figures.py` in this directory; only the Python standard library is used. It rewrites the two CSVs and `simulation-checks.json`. This is an independent reproduction from stated assumptions, not Fable's missing original program or a claim that Sam previously ran the experiment. `update_figures.py` uses those CSVs and the archived source SVGs to update the three derived illustrations while preserving their layout; it also records why the HNSW schematic changed.

## Daisyworld

Watson and Lovelock (1983), equations 1–8: daisy coverage grows according to free ground, local temperature-dependent growth and constant death. Planetary albedo determines radiative-equilibrium temperature; albedo contrast sets local daisy temperature. All constants are in the code and source note. Luminosity is swept upward from 0.60 to 1.70 in increments of 0.01, taking the last equilibrium as the next initial condition. Each absent type is reseeded at coverage 1e-8 before relaxation, an explicit colonization convention. This is not a bidirectional hysteresis sweep.

Euler integration uses dt=0.1 over 4,000 model time units per point. Halving dt to 0.05 changes the computed living-planet temperature by less than 0.000003°C. Daisies survive at sampled luminosities 0.71–1.55; temperatures across that interval range roughly 19–29°C. The finite sampling should not be mistaken for exact bifurcation thresholds. The example demonstrates regulation under chosen growth/albedo rules, not proof of global selection or intelligence in real Gaia.

## Serving goodput

A hypothetical server admits up to 128 conversations. Poisson arrivals, seed 20261120 + 100×arrival rate; 200 output tokens; separate uncongested prefill of 0.15 s after admission. A decode iteration takes 0.020 + 0.0006N seconds for N ready conversations. Goodput requires the first token within 2 s and average subsequent token gap no more than 65 ms. Requests completing in [300, 1800) seconds supply rates, following five minutes of warm-up.

The highest sampled goodput is about 4.909 answers/s at five arrivals/s, with mean completed latency about 10.191 s and average in-flight population about 49.923. The finite-window Little's-law comparison is approximate because observation-window boundary requests differ. Over capacity, queues grow: those points are stress tests, not stationary systems. Maximum sampled throughput is about 6.605/s; goodput falls to zero by 6.5 arrivals/s. No GPU model, provider benchmark, prefill contention or accuracy model is implied. Altering the service curve, output length or timing promises changes the result.

## Figure provenance

`source-assets/` preserves all five incoming figures unchanged. The canon retains two byte-identically. Three derived SVGs carry a source SHA-256 and describe their transformation; their former C2PA signatures are removed because they no longer attest to the edited bytes. All five were rendered with Quick Look and visually inspected. Source-code checks cover numerical consistency, not publication layout at every final print size.
