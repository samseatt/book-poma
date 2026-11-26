# Verification

- Canonical target checked against the saved pre-adoption hash; all incoming source files checked unchanged before installation.
- 27 distinct footnotes, 27 references, no missing or unused definition; no duplicate IDs within the chapter. Book-wide collision check is included in installation preparation.
- Five image links: existing chapter ornament and four new vectors. All new vectors have accessible titles/descriptions, grayscale colors and verified paths.
- All thirteen incoming comments and all nine Fable-base comments preserved. Opening and ending compared exactly; all six recovery phrases present once.
- Pandoc parsed the final Markdown: eight math nodes, three display blocks (logistic ODE, logistic map and the three-equation SIR system). The display equations were rendered with MathML and visually inspected.
- All four SVGs rendered and visually inspected at 1,000 pixels wide. No crossed labels or missing arrow sources. The final map spells out “Period 4.” Publication print pagination was not run.
- Logistic curve is analytic: r=0.8 and N(0)=0.02K; N=K/2 at log(49)/0.8. Exponential extrapolation uses the same initial population and growth parameter.
- Logistic map: 1,401 r samples, 2,500 discarded transients, 160 retained states; numerical period checks give 2, 4 and 3 at r=3.2, 3.5 and 3.83. Finite numerical sampling is stated.
- SIR: fourth-order Runge–Kutta, dt=0.1 day. Population fractions remain nonnegative and sum to one within 1e-12; sampled peaks match analytic peaks within 1e-5 (the larger difference is time-grid sampling). Step-halving verifies integration error below 1e-8. Initial effective R includes the susceptible fraction. Both near-threshold runs eventually fade; panel scales are expressly different.
- Input/source snapshots and differences are retained. Review is claim-focused, not a declaration that every cited book was reread or that the optional patient study is complete.
