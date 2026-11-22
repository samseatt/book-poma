# Rung 12 figures — placement, captions and checks

22 November 2026. Four original vector figures prepared for the first-pass review. The SVGs are staged here, not installed in canon. Use their existing filenames when the reviewed manuscripts are adopted. All labels and strokes are grayscale; previews were inspected at 760 px width. No raster tracing or third-party artwork is used.

## Chapter 12: phase and nucleation

- Asset: `assets/12-chapter/phase-and-nucleation.svg`
- Place after the classical nucleation paragraph, before “Systems remember.”
- Future manuscript reference: `assets/12-chapter/phase-and-nucleation.svg` (match the canonical unit's established relative-path convention during adoption).
- Caption: **Two routes to collective change.** A continuous symmetry-breaking model loses its central minimum as temperature crosses the critical point. A metastable phase instead requires a seed large enough to cross a free-energy barrier. Both concern collective order; they are different mechanisms.
- Alt text: A pair of free-energy plots. The first has one minimum at zero order parameter above the transition and two nonzero minima below it. The second rises to a critical-radius barrier and then falls, separating shrinking from growing nuclei.
- Checks: panel A uses reduced `f=m⁴+a m²`, `a=+1` and `a=−1`. Low-temperature minima at `±1/√2`. Panel B uses `x=r/r*` and `ΔG/ΔG*=3x²−2x³`; maximum at x=1, zero at x=1.5; `r*=2γ/g`, `ΔG*=16πγ³/(3g²)`. These are illustrative models, not social measurements.

## Interlude 12: proper-time paths

- Asset: `assets/12-interlude/proper-time-paths.svg`
- Place at the existing Minkowski `DIAGRAM` comment, after the proper-time explanation.
- Caption: **Same reunion, different elapsed times.** In the home frame, the traveler spends five years going out at 0.6c and five returning at the same speed. The home clock records ten years; the traveling clock records eight. Both join the same departure and reunion. The brief turnaround is idealized.
- Alt text: A flat spacetime diagram with ct vertical and x horizontal on equal scales, a light cone at departure, and two paths to reunion. The home path is straight and vertical; the traveler's path bends outward and back.
- Checks: each traveling leg has proper time `5√(1−0.6²)=4 years`. Equal graphical scales give light rays slopes ±1. Worldlines are timelike. The maximal proper-time statement is restricted to these events in flat spacetime.

## Interlude 12: gravity and clocks

- Asset: `assets/12-interlude/gravity-and-clocks.svg`
- Place at the existing two-clock `DIAGRAM` comment in “Gravity is mostly time.”
- Caption: **Gravity and clock rates in the weak-field limit.** Near Earth's surface, a held clock one metre higher gains about 9.4 picoseconds per day. A slowly moving free ball falls toward lower gravitational potential, where held clocks run more slowly. The two effects are related through the same weak-field metric; clock hands do not pull the ball.
- Alt text: Identical clocks held on a high shelf and near the floor, with the upper clock slightly ahead. Beside them, successive positions of a ball trace a downward-curving path. A height bracket and formula give the relative clock-rate difference.
- Checks: `gΔh/c² × 86400 s = 9.427... ps` for `g=9.80665 m/s²`, `Δh=1m`, `c=299792458m/s`. Rate difference in dial positions is deliberately exaggerated. This is a static weak-field/slow-motion illustration, not a claim that all gravitation reduces to a scalar clock-rate gradient.

## Interlude 12: horizon light cones

- Asset: `assets/12-interlude/horizon-light-cones.svg`
- Place at the existing light-cone `DIAGRAM` comment in “Where time stops, for someone.”
- Caption: **The future turns inward.** These local radial cones use ingoing Painlevé–Gullstrand coordinates for a nonrotating, uncharged black hole. Outside the horizon an outward future remains possible; on it, outgoing light remains on the horizon; inside, all future paths lead to smaller radius. The visual tilt depends on coordinates; the causal restriction does not.
- Alt text: Three local future cones at radii 2, 1 and 0.6 times the horizon radius. The outgoing boundary points right outside, vertically along the horizon, and left inside. The other boundary points inward in each case.
- Checks: radial metric `ds²=c²dt_PG²−(dr+c√(r_s/r)dt_PG)²` gives null slopes `dr/d(ct_PG)=−√(r_s/r)±1`. At r/rs=2 these are approximately −1.707,+0.293; at 1, −2,0; at 0.6, −2.291,−0.291. Cones are local tangent objects, not straight extended photon paths. Local light speed remains c. See Hamilton and Lisle's [river-model paper](https://arxiv.org/abs/gr-qc/0411060).

## Reproduction

`python scripts/draw_figures.py` recreates the SVGs and `figure-math-checks.json` using the standard library. `python scripts/render_figures.py` uses the installed macOS Google Chrome in headless mode, a task-specific temporary profile, and local HTML wrappers to recreate the previews. It does not open or alter the user's browser session. SVG XML parses successfully; geometry/numerical checks pass. The initial render exposed label intersections, which were repaired and rerendered before delivery.

Keep the incoming `DIAGRAM` comments as provenance; place the resulting images beside them. Do not delete hidden comments merely because the figures now exist.
