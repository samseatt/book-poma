![](../assets/shared/interlude-gear.png)

<!-- Codex diagnostic and narrative pass, 2026-12-08. Local revisions recorded in work/volume-2-drafting/diagnostic-upgrade-2026-12-08/. -->

<!-- AI-assisted: rebuilt from Sam's two vignette drafts and the new plan; Sam's own lines kept wherever they survived; awaiting Sam's pass. Diagram requests for Codex are marked DIAGRAM. -->

INTERLUDE 12

# The Shape of Time

*Time, Entropy and Coordination*

*TIME*

The Omega wasn't new, but to me it was sacred. My father had worn it since he came to pick me up a decade before. Then he handed it down to me, somewhere between twelve and fourteen: the last letter of the Greek alphabet, my first serious watch, and never once in the custody of *Pulp Fiction*'s Captain Koons. It was a machine that claimed to keep time, on the wrist of a boy who could barely keep his homework straight.

Naturally, I opened it.

I wanted to see how it worked. Telling time was the boring part. That was a fixed feature, not movement: the hands kept coming back to the same places, twice a day, every day, a metronome reinforcing conformity. What was interesting was how all that stasis came about, whatever purposeful structure sat under the dial. (That's how I'd put it now. At the time, I mostly wanted the hands without the glass in the way.) So I took to taking the glass off. I may also have pried at the back for a look at the machinery itself, though I can't swear to it.

Then one morning, as we were getting ready to leave, me for school and him for work, he was about to back the car out of the driveway when he glanced at my wrist.

"Where is the glass?"

I lied, and looked down at the watch with great surprise, as though I were noticing for the first time.

He was furious. He stopped the car, which on those mornings said a lot by itself: he had to drop us at our schools and still make it to his own work on time. Then he said it:

"I don't even mind that you took the glass off. But I hate lying."

The Omega is gone now. It soon lost out to those early digital watches, languished in some drawer, and was eventually lost to the same time it was so good at pretending to find. But what happened and what I said happened came apart in that car, and the older I get, the more I see the same gap at larger scales. Systems drift, and the stories about them drift faster, usually toward whatever is most comfortable. Civilizations become very good at telling themselves what they'd prefer to be true. So we build clocks, and calendars, ledgers, census forms, logs and the rest of the measurement paraphernalia, partly to measure the world and partly to keep ourselves honest about it: to put a grid under the drift, so that this happened before that, and a convenient story can be checked against the timestamped record.

The record can be unflattering in a quieter way, too. A clock can show that an enormous amount of ticking went on and the hands ended up exactly where they started. My father's Omega, ticking away behind its missing glass, was a small model of the civilization of Chapter 12: extremely busy and hardly moving.

And there was something I didn't understand until much later. When I took the glass off that watch, I wasn't looking at time. I was looking at space: a dial, hands, gears turning through angles. A clock never shows you time directly. It shows you one motion and asks you to compare it with another. So in this interlude, we do what I did to that Omega, only with better manners: we pry the glass off time itself and look at the gears.

## The Clock Behind the Clocks

For most of history, time seemed too obvious to need a theory. The sun rose and set; seasons turned; people aged. When natural philosophers finally formalized it, they did so in the image of a perfect clock. In 1687, Isaac Newton wrote that "absolute, true, and mathematical time, of itself, and from its own nature, flows equably without regard to anything external."[^v2-i12-newton] Newton's time was a single universal clock, ticking identically everywhere, in the background of all events, whether or not anything happened at all.

It was a magnificent assumption, and an enormously productive one. Newtonian mechanics predicted eclipses, guided cannonballs, set the tides into equations and, two centuries later, still sufficed to send spacecraft to the Moon. But even Newton's contemporary Gottfried Leibniz objected that time couldn't be a thing in itself. It was, he argued, merely the order of successive events, the way space is the order of things existing together.[^v2-i12-leibniz] If nothing changed, there would be no time to speak of. The argument between Newton's time as a container and Leibniz's time as a relation never fully ended. Physics merely changed sides of it, more than once.

## Clocks That Disagree

The first great blow to Newton's absolute time came from light. In the nineteenth century, James Clerk Maxwell's equations showed that light is a wave in electric and magnetic fields, traveling at a fixed speed, *c*, about 300,000 kilometers per second. Fixed relative to what? Physicists assumed an invisible medium, the luminiferous ether, but experiments, most famously Albert Michelson and Edward Morley's in 1887, couldn't detect the Earth moving through it.[^v2-i12-mm] In 1905, Albert Einstein took the bold way out: he dropped the ether and made two postulates. The laws of physics are the same for everyone moving at constant velocity, and the speed of light is the same for every such observer, however fast they're moving relative to its source.

Something has to give for both to be true, and what gives is time. If two observers moving relative to each other must measure the same speed of light, they must disagree about distances and durations. A clock moving relative to you ticks more slowly, by your measurement, than a clock at rest beside you, by a factor physicists call gamma:

$$\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}$$

At everyday speeds, *v* is so much smaller than *c* that gamma is indistinguishable from one, which is why Newton was right for so long. At ninety percent of the speed of light, gamma is about 2.3; a moving clock ticks less than half as fast as yours. The effect has been measured countless times. Unstable particles called muons, created when cosmic rays strike the upper atmosphere, live on average about two microseconds before decaying, far too short to reach the ground even at nearly the speed of light. Yet they reach the ground in large numbers, because, from our frame, their clocks run slow.[^v2-i12-muons]

Even simultaneity, Newton's universal "now," came apart. Two events that happen at the same moment for one observer can happen at different moments for another moving relative to the first. There is no single cosmic present slicing through the universe. There are only the presents each observer slices for themselves.

### What the clocks actually measure

It's tempting to summarize all this as "time slows down when you move fast," and it's worth being a little skeptical of that phrase, because it smuggles Newton's picture back in, as if there were a substance called time, flowing at different rates in different places. A more careful reading is less dramatic and more interesting. In 1908, Einstein's former teacher Hermann Minkowski showed that special relativity is simplest when space and time are combined into a single four-dimensional geometry, spacetime. Observers moving differently slice that geometry into "space" and "time" differently, the way two people standing at different angles to a table disagree about its length and width while agreeing on its diagonal. What every observer agrees on is the **spacetime interval** between two events:

$$s^2 = (c\,\Delta t)^2 - (\Delta x)^2 - (\Delta y)^2 - (\Delta z)^2$$

The interval plays the role that distance plays in ordinary geometry, with one strange difference: the minus signs, which make time and space different in kind. For any object moving slower than light, the interval, added up along its path through spacetime, its worldline, and divided by *c*, gives its **proper time**: the time its own clock actually records. For a path that turns or accelerates, the adding up is an integral, taken in any one inertial frame with its own time *t*:

$$\tau = \int \sqrt{1 - v^2/c^2}\; dt$$

<!-- DIAGRAM (greyscale): A Minkowski spacetime diagram. Vertical axis labeled "time (ct)," horizontal axis "space (x)." Two 45-degree lines through the origin form a light cone (upper cone: future; lower cone: past; outside: elsewhere). Two worldlines connect the same two events: one straight and vertical (the stay-at-home twin), one bent outward and back (the traveling twin), labeled with their proper times, the bent path's shorter. -->

<!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->
![Same reunion, different elapsed times. In the home frame, the traveler spends five years going out at 0.6c and five returning at the same speed. The home clock records ten years; the traveling clock records eight. Both join the same departure and reunion. The brief turnaround is idealized.](assets/12-interlude/proper-time-paths.svg){width=95% fig-alt="A flat spacetime diagram with ct vertical and x horizontal on equal scales, a light cone at departure, and two paths to reunion. The home path is straight and vertical; the traveler's path bends outward and back."}
<!-- End AI draft 2026-11-22. -->

That reframes the famous twin paradox. One twin stays home; the other travels away at high speed and returns. The traveler comes back younger, not because time "slowed down" for her in some mysterious substance, but because she took a different path through spacetime between the same two events, departure and return, and the path she took is shorter in proper time. Clocks, on this view, are like odometers: two cars driving from one city to another by different roads will register different distances, and nobody concludes that distance itself was flowing at different rates. In relativity, the straightest path between two events, the one a free, unaccelerated clock follows, is the one with the *most* proper time, which is why the twin who stays home ages more.

<!-- AI draft, 2026-11-13. -->
There is a way of saying this that I find hard to forget. Rearranged, the interval says that every object moves through spacetime at one fixed rate. Sit still, and all of that motion goes into time: you travel into the future at one second per second, flat out. Start moving through space, and some of it is diverted, so your clock falls behind one that stayed home. Nothing in the universe is ever at rest. The most a thing can do is spend all its motion on getting older.[^v2-i12-fourvelocity]
<!-- End AI draft 2026-11-13. -->

So special relativity doesn't so much tell us what time is as tell us what clocks do: each one measures the length of its own path through a four-dimensional geometry. That's already a long way from Newton's universal river. But special relativity still treats spacetime as a fixed stage, flat and unchanging, on which things happen. The real revolution came when Einstein made the stage itself part of the play.


## When the Stage Joined the Play

In 1907, Einstein had what he later called the happiest thought of his life: a person falling freely doesn't feel their own weight.[^v2-i12-happiest] Drop a closed elevator down a shaft, and everything inside floats, as if gravity had been switched off. Put the same elevator in deep space and accelerate it upward, and everything inside presses to the floor, as if gravity had been switched on. No experiment performed inside a small enough box can tell the difference; across a large one, the slight change in gravity from floor to ceiling, the tide, would give it away. This is the **equivalence principle**, and its everyday face is a fact Galileo is said to have tested from a tower: all objects fall at the same rate, whatever they're made of. Modern experiments have confirmed it to within a few parts in a million billion.[^v2-i12-microscope] (Chapter 1 gave a reason it has to be so: a force that acts on everything can be consistent only if it acts on everything alike.)

Einstein took the principle at its word. If falling feels like floating, then perhaps a falling body isn't being pulled by a force at all. Perhaps it's simply moving as straight as it can, through a spacetime that is itself curved. On a curved surface, the straightest possible paths, called geodesics, can converge or diverge: two travelers setting off due north from different points on the equator, each walking perfectly straight, will meet at the pole, and might conclude that a force drew them together. In general relativity, that's gravity. The Earth isn't pulling the Moon. The Moon is following the straightest path available to it, through a spacetime bent by the Earth's presence.

### The equations

It took Einstein eight more years, and a great deal of unfamiliar mathematics, to say precisely how matter bends spacetime. The result, published in November 1915, fits in a single compact line, here with the cosmological term added later:[^v2-i12-efe]

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}\,T_{\mu\nu}$$

It looks forbidding, but each part has a plain meaning.

The left side describes **geometry**. The symbol $g_{\mu\nu}$, the **metric**, is spacetime's rulebook for measurement: at every point, it tells you how to turn coordinates into actual distances and actual durations, how long a ruler is and how fast a clock ticks. The little indices μ and ν run over the four dimensions, one of time and three of space, so the metric is really a four-by-four table of numbers at every point, sixteen entries of which ten are independent. From the metric, and from how it changes from place to place, one computes the **Einstein tensor**, $G_{\mu\nu}$, which captures the part of spacetime's curvature that matter directly sources: in particular, how a small ball of freely falling particles would change its volume as it moves. (It isn't all of the curvature. Even in empty space, tidal stretching and squeezing can remain, which is how gravitational waves cross the void.) The term $\Lambda g_{\mu\nu}$ contains the **cosmological constant**, Λ, which Einstein added in 1917, reportedly called his biggest blunder, and which is now back in favor as the simplest description of the dark energy accelerating the expansion of the universe.

The right side describes **matter and energy**. The symbol $T_{\mu\nu}$, the **stress-energy tensor**, records the density of energy (including mass, through E = mc²), the flow of momentum, and the pressures and stresses at each point. Not only mass curves spacetime, in other words. So does pressure, and so does the energy of light.

In between sits the conversion factor, 8πG/c⁴, where *G* is Newton's gravitational constant. It's tiny, about 2 × 10⁻⁴³ in standard units, which says that spacetime is extraordinarily stiff: it takes enormous concentrations of mass and energy to bend it much. That stiffness is why we live our lives without noticing that we're floating in a curved geometry, and why Newton's mechanics worked so well for so long.

John Wheeler compressed the whole equation into a dozen words: "Spacetime tells matter how to move; matter tells spacetime how to curve."[^v2-i12-wheeler] <!-- AI draft, 2026-11-21. -->In Chapter Δ's terms, that's a milieu and its holons in a single line: the surround shapes what the parts can do, and the parts make the surround. Nowhere else in physics is the reciprocity so exact.<!-- End AI draft 2026-11-21. --> The equation is really ten coupled equations, one for each independent entry in the metric, and they're nonlinear: the geometry responds to itself, so that gravity, in effect, gravitates, though the energy of the gravitational field can't be pinned down point by point the way matter's can. That's why they are, in all but the most symmetrical cases, ferociously hard to solve, and why physicists needed supercomputers to simulate two black holes colliding.

### Gravity is mostly time

Here's the part I find most beautiful, and most relevant to this interlude. For weak gravitational fields and slow-moving bodies, which describes nearly everything in the solar system, almost all of the curvature that matters is in the time part of the metric. Near a mass, clocks run slower: a clock at a gravitational potential Φ below a distant observer ticks slower by a fraction of about |Φ|/c², taking the distant potential as zero. And that difference in the rate of clocks is, to a very good approximation, all that Newtonian gravity is. A dropped apple falls because the straightest path through spacetime bends toward the place where time runs slower. In the most literal sense general relativity allows, things fall toward slower time. (This is a route for weak, static fields and slow bodies, not a full definition of gravity; within that scope, it's exact enough to run GPS.)

<!-- DIAGRAM (greyscale): Two identical clocks, one on the floor and one on a high shelf, with slightly different readings; beside them, a ball's trajectory curving downward, annotated "falling toward slower time." Optional inset: the gravitational redshift of a light signal climbing from the floor to the shelf. -->

<!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->
![Gravity and clock rates in the weak-field limit. Near Earth's surface, a held clock one metre higher gains about 9.4 picoseconds per day. A slowly moving free ball falls toward lower gravitational potential, where held clocks run more slowly. The two effects are related through the same weak-field metric; clock hands do not pull the ball.](assets/12-interlude/gravity-and-clocks.svg){width=95% fig-alt="Identical clocks held on a high shelf and near the floor, with the upper clock slightly ahead. Beside them, successive positions of a ball trace a downward-curving path. A height bracket and formula give the relative clock-rate difference."}
<!-- End AI draft 2026-11-22. -->

That isn't a metaphor, and it has been measured with increasing precision. In an experiment reported in 1960, Robert Pound and Glen Rebka sent gamma rays up and down a 22.5-meter tower at Harvard and detected the tiny shift in their frequency predicted by gravitational time dilation.[^v2-i12-poundrebka] In 1971, Joseph Hafele and Richard Keating flew atomic clocks around the world on commercial airliners and found them ahead of, or behind, clocks on the ground, by the amounts relativity predicted from their speed and altitude.[^v2-i12-hafele] Today, the satellites of the Global Positioning System, about twenty thousand kilometers up, have clocks that run faster than ground clocks by about forty-five microseconds a day because of weaker gravity, and slower by about seven because of their speed, a net gain of about thirty-eight. Left uncorrected, that would throw positions off by roughly ten kilometers a day.[^v2-i12-gps] Your phone's map works because general relativity is right. And the most precise optical clocks now detect gravitational time dilation across heights of a fraction of a millimeter.[^v2-i12-optical] Raise one end of the room, and time there runs measurably faster.

General relativity has survived extraordinarily precise tests in the regimes we can reach. It explained the slow drift in Mercury's orbit that had puzzled astronomers for half a century; it predicted the bending of starlight around the Sun, confirmed during the solar eclipse of 1919; and it predicted ripples in spacetime itself, gravitational waves, first detected directly in 2015, from two black holes merging over a billion light-years away.[^v2-i12-ligo]

### Where time stops, for someone

Push the bending far enough, and general relativity predicts black holes. Squeeze any mass, one that doesn't spin and carries no charge, inside a radius called the Schwarzschild radius,

$$r_s = \frac{2GM}{c^2}$$

(about three kilometers for a mass like the Sun's, and about nine millimeters for the Earth's), and the curvature becomes so strong that nothing, not even light, can escape from inside it. The boundary is the event horizon.

Time near a horizon behaves in ways that sharpen this interlude's theme. To a distant observer, a clock falling toward a black hole ticks slower and slower, its light growing redder and dimmer, and appears to freeze at the horizon, never quite crossing it. Yet for the falling clock itself, nothing special happens locally at the horizon, at least for a black hole big enough that its tides there are gentle: it crosses in a finite time on its own clock and carries on toward the center. Inside, the roles of space and time are, in a sense, exchanged: the direction toward the center becomes the future, as unavoidable as tomorrow. At the very center, general relativity predicts a singularity, where curvature becomes infinite and the theory breaks down, a sign that it isn't the last word. Chapter 11's black hole information paradox lives at the horizon, where quantum mechanics and general relativity are forced into the same room. <!-- AI draft, 2026-11-21. -->(Chapter 11 and Chapter Δ borrowed this horizon for the book's own ceremony: stillness seen from afar, acceleration felt from inside. The physics is gentler than the ceremony. A faller into a large black hole notices nothing at the crossing; only the ceremony's clock quickens.)<!-- End AI draft 2026-11-21. -->

<!-- DIAGRAM (greyscale): Light cones along a path approaching a black hole, tipping progressively inward until, inside the horizon, every future-directed direction points toward the center. -->

<!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->
![The future turns inward. These local radial cones use ingoing Painlevé–Gullstrand coordinates for a nonrotating, uncharged black hole. Outside the horizon an outward future remains possible; on it, outgoing light remains on the horizon; inside, all future paths lead to smaller radius. The visual tilt depends on coordinates; the causal restriction does not.](assets/12-interlude/horizon-light-cones.svg){width=95% fig-alt="Three local future cones at radii 2, 1 and 0.6 times the horizon radius. The outgoing boundary points right outside, vertically along the horizon, and left inside. The other boundary points inward in each case."}
<!-- End AI draft 2026-11-22. -->

### The age of everything

There's one more surprise. If clocks everywhere run at different rates, depending on motion and gravity, can we even speak of the age of the universe? We can, because on the largest scales, matter is spread out evenly, and the universe is expanding. Cosmologists define a **cosmic time**: the time recorded by clocks that move along with the expansion, at rest relative to the cosmic microwave background, the afterglow Chapter 1 heard as a hiss. Fitting the observations to the standard cosmological model gives an age, in that cosmic time, of about 13.8 billion years.[^v2-i12-planck] It's a privileged time, but a practical rather than an absolute one, picked out by how the matter happens to be arranged rather than by any law that demands it.

Nobody has retrieved an Omega that was wound at the Big Bang. The age is inferred from the machinery we think governed the expansion. That machinery can be tested against other observations, and has earned considerable trust; the precision of its fitted answer still isn't a certificate that every assumption beneath it is complete. Even a cosmic clock needs its back opened.

<!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->
This is also where a debt from Chapter 1 comes due: what happens to energy in an expanding universe. Locally, energy and momentum still obey a conservation law; the field equations demand it. What general relativity does not generally supply is a conserved global total. Energy conservation, as Emmy Noether showed, is the shadow of a time symmetry. The laws can stay the same while the spacetime they describe changes. A generic expanding universe lacks the global time-translation symmetry that would give us that conserved total. So when light from a distant galaxy arrives stretched and redder, carrying less energy than it set out with, we need not assign the difference to some unseen reservoir. In general, there's no cosmic ledger in which to enter it.[^v2-i12-energy]
<!-- End AI draft 2026-11-22. -->

And general relativity permits stranger things still. In 1949, the logician Kurt Gödel, Einstein's walking companion at Princeton, found a solution to the field equations describing a rotating universe in which paths through spacetime loop back to their own past.[^v2-i12-godel] Our universe doesn't appear to be like that. But the fact that the equations allow it says something important: general relativity treats time as part of a geometry, and geometries can have shapes in which "before" and "after" don't line up the way our clocks and calendars assume.

So, from Newton's universal river, we've arrived at something very different: a four-dimensional geometry that bends with its contents, in which every clock measures the length of its own path, gravity is largely the difference in the rates of clocks, and there's no universal present. What general relativity doesn't explain is why time has a direction at all. Its equations work equally well run forward or backward. A film of a planet orbiting the Sun looks just as plausible played in reverse. And yet we remember yesterday and not tomorrow, eggs break and don't unbreak, and my father's Omega ran down rather than up. The direction must come from somewhere else.


## The Frontier of Time

General relativity is more than a century old, but its experimental success does not make it the last word on time. It has to be reconciled with quantum mechanics, and when physicists try, time is the first casualty.

In 1967, Bryce DeWitt wrote down an equation, building on work by John Wheeler, describing the quantum state of an entire universe obeying general relativity. The Wheeler–DeWitt equation has a famous and unnerving feature: it contains no external time parameter.[^v2-i12-wdw] In this description the universe, taken as a whole, just *is*; its evolution cannot be read against an outside clock. This is known as the problem of time, and it has several faces. In quantum mechanics, time is a fixed external parameter, the clock on the laboratory wall against which everything else changes. In general relativity, time is part of the dynamical geometry, bent by whatever it contains. The two theories don't merely disagree about details; they disagree about what kind of thing time is.

<!-- AI draft, 2026-11-13. -->
There is a scale at which the quarrel can't be put off. To see something small, you need a probe of short wavelength, which means high energy. Pack enough energy into a small enough region, and general relativity says it collapses into a black hole and hides what you were trying to see. The two effects meet at the Planck length and the Planck time:

$$\ell_P = \sqrt{\frac{\hbar G}{c^3}} \approx 1.6 \times 10^{-35}\ \text{m}, \qquad t_P = \frac{\ell_P}{c} \approx 5.4 \times 10^{-44}\ \text{s}$$

Below those, "how far" and "how long" may have no meaning that any instrument could give them. And quantum mechanics would put spacetime itself into superposition there, which leaves no single clock on the wall for the Schrödinger equation to tick against. (Nobody has found an indivisible Planck tick, either; these scales mark where our theories stop, not a known grain of time.) A quantum theory needs a time to evolve in. A theory of gravity says time is one of the things evolving.[^v2-i12-planckscale]
<!-- End AI draft 2026-11-13. -->

One proposed answer is that time isn't fundamental at all, but emerges from correlations. In 1983, Don Page and William Wootters showed that a universe which is static as a whole can contain a subsystem, a clock, whose correlations with everything else look, from inside, exactly like the passage of time.[^v2-i12-pagewootters] Time, on this view, is what entanglement between a clock and the rest of the world feels like from inside. In 2014, a team in Italy demonstrated the idea in a toy universe of two entangled photons: viewed from outside, the pair was static; viewed relative to one photon, used as a clock, the other evolved.[^v2-i12-moreva] It's a laboratory curiosity, not a theory of the cosmos: a little world of the kind Chapter Φ's Alice went looking for, in which time is something the inside can tell and the outside can't. But it shows that "time from timelessness" isn't merely a slogan.

<!-- Moved from Bob, 2026-11-13; the author's text. -->
Others go further. The physicist Julian Barbour has argued that time doesn't exist at a fundamental level at all, only configurations, and that change is the comparison between them.[^v2-i12-barbour] Carlo Rovelli, whose relational quantum mechanics appeared in Chapter 11, has proposed with the mathematician Alain Connes a "thermal time hypothesis," in which the flow of time emerges from a system's statistical state.[^v2-i12-thermaltime] And causal set theory, developed by Rafael Sorkin and others, models spacetime as a vast set of discrete events related only by which can influence which; its slogan is "order plus number equals geometry," the order giving causal structure and the number of events giving volume, and so duration.[^v2-i12-causalsets] Each of these is a serious research program; none is confirmed.
<!-- End moved passage. -->

Meanwhile, experimenters are pushing clocks into regimes no one has tested. Optical clocks are now precise enough to detect gravity's effect on time across less than a millimeter, as we saw, and researchers are designing experiments to put a single quantum clock into a superposition of two heights at once, so that it would tick at two different rates simultaneously.[^v2-i12-superposedclock] Quantum mechanics on a classical curved spacetime already predicts such effects. These experiments can probe that meeting without waiting for a complete theory of quantum gravity.

There's even a new phase of matter defined by time. In 2012, the physicist Frank Wilczek asked whether a system could break the symmetry of time the way an ordinary crystal breaks the symmetry of space, settling into a pattern that repeats in time rather than in space. The idea turned out to be impossible in its original form, but a modified version, a "discrete time crystal" that ticks at a multiple of the rhythm with which it's driven, was realized in 2016 and 2017, first in a chain of trapped ions and then in diamond.[^v2-i12-timecrystal] It's a clock that keeps its own rhythm, robustly, at a multiple of the beat that drives it: tapped once a second, it answers every two seconds, and won't be talked out of it.

And the largest clocks are dead stars. Pulsars, the spinning remnants of collapsed stars, sweep beams of radio waves past the Earth with a regularity rivaling atomic clocks. By timing dozens of them across the galaxy for years, astronomers can detect gravitational waves too long to fit in any laboratory, as the passing waves stretch and squeeze the space between us and the pulsars. In 2023, several collaborations announced evidence of a background hum of such waves, probably from pairs of supermassive black holes orbiting each other across the universe.[^v2-i12-pta] The galaxy, it turns out, is an instrument for keeping time.

Back on Earth, the clocks have outgrown their own definition. Since 1967, the second has been defined as exactly 9,192,631,770 oscillations of the radiation that matches a particular transition between two closely spaced energy levels of an undisturbed cesium-133 atom. Optical clocks, which tick at the far higher frequencies of visible light, are now about a hundred times more precise, and the international body that governs measurement is preparing a new definition, possibly around 2030, that would keep the second the same length while tying it to a sharper reference.[^v2-i12-second] We're about to redefine the second, not because it was the wrong length, but because we've learned to count more finely than our definition allows.

## Why Time Has a Direction

None of this, though, tells us why time runs one way. The laws of mechanics, electromagnetism and general relativity work equally well forward and backward. Film two billiard balls colliding, and the reversed film is just as lawful. Yet nobody has ever seen an egg unscramble, a coffee cup unmix its cream or smoke gather itself back into a cigarette.

The answer, worked out by Boltzmann and refined ever since, is the **second law of thermodynamics**: in an isolated system, entropy, the measure Chapter 12 introduced as the number of microstates behind a macrostate, almost never decreases. The reason is counting, not force. There are vastly more disordered arrangements of cream and coffee than ordered ones, so a system wandering among its possible microstates almost always drifts toward the macrostates with more of them. The egg could unscramble; nothing in the laws forbids it. It's just so overwhelmingly improbable that the universe's age isn't long enough to expect it. The arrow of time, in this view, is a statistical arrow.

But statistics alone can't give an arrow; they cut both ways. If you find a half-melted ice cube in a glass and ask what it was like a minute ago, the same counting argument that predicts it will be more melted in a minute also predicts it was more melted a minute ago, since there are far more ways to have reached its present state from a more disordered one. The counting is symmetric. To get an arrow, you need one more ingredient: the past must have been more ordered than the present. And following that back as far as it goes leads to the beginning. The universe must have started in a state of extraordinarily low entropy. Philosophers call this assumption the **Past Hypothesis**: the arrow of time isn't written into the laws, but into the initial conditions.[^v2-i12-pasthypothesis] Every record, every memory, every footprint and every photograph points toward the past because entropy was lower there.

That raises an odd puzzle. The early universe, as the cosmic microwave background shows, was a nearly uniform, hot gas, which sounds like maximum entropy, the most disordered state possible. How could it have been low-entropy? The answer, emphasized by Roger Penrose, is gravity. For ordinary gases, uniformity is disordered; but for gravitating matter, the opposite is true: clumping is the high-entropy direction, ending in black holes, which, as Bekenstein and Hawking showed, are the highest-entropy objects there are. A smooth, uniform universe is, gravitationally, a fantastically ordered one. Penrose estimated, counting every possible arrangement of the universe's matter and geometry as equally likely, that the odds of a universe beginning so smooth by chance are one in ten to the power of ten to the power of 123, a number with more zeros than there are particles in the observable universe, and proposed that some still-unknown law constrains the gravitational degrees of freedom at the beginning.[^v2-i12-penrose] Why the universe began so special remains, in this book's language, the best candidate for a confounder hole in all of physics: a cause outside the frame of every explanation we have. (Chapter 1 placed a bet on this hole. Count worlds by the length of their recipes, as Russell Standish does, and a smooth start is the cheap one: the beginning an observer should expect to find behind her. That doesn't refute Penrose's number, which answers a different question with a different measure; it means the size of the surprise depends on how we count. It's a wager, and the hole stays on the map until someone settles it.)

From there, the other arrows of time follow. The thermodynamic arrow, entropy increasing, is the master. The radiative arrow, waves spreading outward from sources rather than converging on them, also needs the right boundary conditions; the entropy law alone does not choose outgoing waves. The psychological arrow, remembering the past and not the future, follows because memory is a physical record, and lasting records form, in practice, in the direction of increasing entropy. The cosmological arrow, the expansion of the universe, points the same way, though whether it's connected to the others is debated. (Chapter 1 sided with those who say it is: the expansion keeps raising the ceiling on disorder faster than matter can reach it.) And there's one more arrow, small and strange, that doesn't come from entropy at all.

### The universe's slight limp

Chapter 1 spoke of a universe with a slight limp: the small asymmetries in the laws of physics that let matter survive the early universe instead of annihilating with antimatter. One of them is an asymmetry in time itself. Physicists combine three mirror operations, C (swapping particles for antiparticles), P (reflecting space as in a mirror) and T (running time backward), and a deep theorem of quantum field theory guarantees, under its usual assumptions, that the combination of all three, CPT, is an exact symmetry. In 1964, James Cronin and Val Fitch found that particles called neutral kaons violate CP, the combination of the first two.[^v2-i12-cronin] If CPT holds, CP violation implies T violation: the laws governing these particles must distinguish past from future. In 2012, the BaBar experiment at Stanford observed the time-reversal violation directly, in the decays of B mesons.[^v2-i12-babar]

The effect is tiny, confined to the weak force, and far too small to explain the everyday arrow of time, which remains thermodynamic. But it means that time's direction isn't entirely a matter of initial conditions after all. Somewhere in the grammar of particles, the laws themselves lean very slightly one way. Why they do, and what it means that the arrow shows up in the identity of particles, belongs to the next interlude.


<!-- AI draft, 2026-11-13. -->
## Two Things Called Time

This interlude has now told two stories and called both of them time. It's worth asking whether they are about the same thing.

The first is the time of geometry. It is a length: the length of a path through spacetime, read off by whatever clock travels it. It comes in seconds. It differs from one observer to the next, it bends with gravity, and it has no direction at all. Nothing in Einstein's equation prefers later to earlier, and nothing in it picks out a moving *now*. On one popular reading, the whole of history is simply there, like a landscape: the block universe. It's a reading of the geometry, not an extra experimental result.

The second is the time of entropy. It is a direction: the way the egg breaks, the way records pile up. It doesn't come in seconds. Entropy can tell you that the cold coffee came after the hot, not how long the cooling took. <!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->It's tempting to say that time is simply the universe spending its entropy gap, the distance between its low-entropy beginning and the maximum still ahead. The idea is worth keeping, in its place. The gap gives the arrow and points to an origin, the special beginning; it isn't a stopwatch. Two systems can spend the same amount of entropy in a second or in a million years. Duration, direction and origin are three questions: the gap helps explain the direction, while its own origin remains open.<!-- End AI draft 2026-11-22. --> This thermodynamic arrow belongs to the coarse-grained description: entropy counts the arrangements compatible with a macrostate. And where the geometric kind rests on a law, this kind rests on a fact about the beginning.

So one is a ruler without an arrowhead, and the other is an arrowhead without a ruler. They are logically independent. A frictionless pendulum in empty space would mark duration forever without once distinguishing forward from back. A cooling cup marks forward from back without marking duration. I think we call them by one name because we never meet them apart, and the reason we never meet them apart was sitting under the dial of my father's watch.

### Why a clock needs both

<!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->
Whether or not I ever got the back off that Omega, I know what was inside it, because every mechanical watch of its kind holds the same two machines. One is the balance wheel, swinging back and forth: nearly frictionless, nearly reversible, each swing the same as the last. That's the ruler. The other is the escapement, fed by the mainspring. At each swing it lets one tooth of a wheel slip, gives the balance a small kick and moves the hands on. In a real watch, that step isn't undone. It turns stored energy into a click and a little heat, and it's what makes a tick a count instead of a wobble. That's the arrow, or at least its working part. Take the escapement away and the wheel goes on swinging, but nothing counts the swings, and the watch tells no time.

How general is that? Over the past decade, physicists have worked out the thermodynamics of clocks that run on their own, from a few quantum levels upward, and measured it in one classical clock, a tiny vibrating membrane. In the models they've studied, a clock trades among four things: how fast it ticks, how regularly, how much its ticks wander and how much entropy it produces. In the regimes they studied, greater regularity came with more entropy produced per tick, roughly in proportion.[^v2-i12-clockcost] That's a real result, and a striking one. It isn't a law for every possible clock.

In 2025, a team showed why not. In their model, an autonomous clock built from many quantum parts carries its tick along a chain coherently, like a wave, without scrambling it at each step, and only the final output becomes an irreversible record. Its precision then grows exponentially with the entropy it produces, not in proportion.[^v2-i12-meier] It doesn't break the second law, and it's a model, not a watch on anyone's wrist. But it sharpens the question. What a clock pays depends on where it keeps coherence, where a tick becomes an irreversible output and which resources we count. A clock is a machine for turning the second kind of time into readings of the first, and the price of a reading is set by where the turning happens.

My father's lesson in the driveway was never a theorem of physics, and the physics doesn't prove it. But it's the moral I took: a record has to cost something, or it isn't one.

<!-- End AI draft 2026-11-22. -->

### Where the two already meet

Physics hasn't united the two, but it has caught them holding hands, and some of the most striking cases are in the neighborhood of gravity. The first hint is an old one. In 1930 Richard Tolman showed that a column of gas in static thermal equilibrium in a gravitational field isn't at one temperature. It is slightly hotter at the bottom, where clocks run slower, by exactly the factor by which the clocks differ, so that temperature times clock rate comes out the same at every height.[^v2-i12-tolman] Heat knows about the geometry of time.

The second is Hawking's. A black hole, the purest piece of geometry there is, has a temperature:

$$T = \frac{\hbar c^3}{8\pi G M k_B}$$

Every constant of this book's physics is in that line: *G* for gravity, *c* for relativity, ħ for the quantum, and $k_B$ for the statistics of the many.[^v2-i12-hawkingtemp] And it has an entropy, proportional to the area of its horizon, as Chapter 11 described. Now read that with Boltzmann's formula from Chapter 12 in hand. Entropy counts microstates. If a horizon has entropy, then geometry has microstates: an astronomical number of hidden arrangements behind one smooth exterior. In a few special cases, string theory has counted them; in general, nobody yet knows what they are.


<!-- End AI draft 2026-11-13. -->

<!-- Moved from Bob, 2026-11-13; the author's text. -->
In 1995, Ted Jacobson showed that Einstein's field equations can be derived from thermodynamics, as an equation of state, if one assumes that every small patch of a horizon, as seen by an accelerating observer, carries entropy in proportion to its area, has the temperature such an observer would measure, and obeys the ordinary rule linking heat to entropy.[^v2-i12-jacobson] Gravity, which we saw is mostly the slowing of clocks, might then be a thermodynamic phenomenon, the way a gas's pressure is.
<!-- End moved passage. -->
<!-- AI draft, 2026-11-13. -->
Jacobson drew the moral himself. If Einstein's equation is an equation of state, then trying to quantize it directly may be like looking for atoms by quantizing the equations of sound. You would get quanta of sound. You wouldn't get air.

That is the cleanest way I know to state one serious proposal for why the large and the small haven't merged, and why this book splits them between two rungs. General relativity may be a macrostate theory: smooth, steady, magnificently reliable, and silent about what it is a macrostate *of*. <!-- AI draft, 2026-11-21. -->Spacetime, on this reading, is a milieu whose holons nobody has met.<!-- End AI draft 2026-11-21. --> The particle physics of the next interlude is a microstate theory that takes its stage for granted. Each assumes what the other would have to explain. Whether the two times are one thing seen at two grains, or two things that happen to share a clock, I'll leave to Bob.

### Ticking without changing

One more piece of physics belongs here, because Chapter 1 left it for this interlude. Why does anything keep going? Part of the answer is that nothing has the option of stopping. In relativity, as we saw, a body at rest is still traveling through time at full speed. In quantum mechanics, classical stillness isn't on offer: a particle can't have both a sharp position and a sharp momentum, so even at absolute zero the atoms of a crystal keep a residual spread, their zero-point motion, and absolute zero itself can't be reached. That spread doesn't mean anything is visibly happening; a crystal in its lowest state is as unchanging as anything gets.

But keeping going isn't the same as changing, and quantum mechanics is exact about the difference. A system with one definite energy *E* has a phase that turns steadily, forever, at a rate set by that energy, and nothing about it that anyone could observe changes at all:

$$\psi(t) = e^{-iEt/\hbar}\,\psi(0)$$

Physicists call it a stationary state: all tick and no tock. That turning phase can't even be seen; shift it by any amount and nothing measurable changes. For such an isolated system to change observably under a fixed Hamiltonian, it needs coherence between different energies, so that its parts turn at different rates and drift out of step, and the drift shows up in what we can measure. Heat alone doesn't do it: a hot system in a statistical mixture of energy states, with no coherence among them, can sit just as still.[^v2-i12-stationary] So a pattern can hold perfectly still while what composes it hums along unseen. That was the Omega's dial, with its hands returning twice a day to where they began, and it was Chapter 12's civilization. Sometimes the motion under a still pattern is repair, the upkeep Chapter 11 said every hosted world owes its floor. Sometimes it's only motion. Telling the two apart is the business of the next rung.
<!-- End AI draft 2026-11-13. -->


## Time in Carbon

Long before physicists argued about what time is, people needed to know what time it was. The first clocks were the sky itself: the sun's shadow on a stick, the phases of the Moon, the rising of particular stars before dawn, which told Egyptian farmers the Nile would soon flood. Sundials and water clocks divided the day; calendars reconciled the year with the Moon, usually badly, which is why so many of them needed priests. Mechanical clocks appeared in European towers in the thirteenth century, ringing the hours for monasteries and markets. In 1656, Christiaan Huygens built the first pendulum clock, improving accuracy from about a quarter of an hour a day to under a minute. A century later, John Harrison's marine chronometer kept time well enough at sea for sailors to work out their longitude, which had been killing ships and sailors for centuries.[^v2-i12-harrison]

Then the railways made time a matter of coordination across distance. Every town had kept its own local time by the sun, so that noon in one city was a few minutes off noon in the next, which hardly mattered at the speed of a horse and mattered a great deal at the speed of a train. A Canadian railway engineer, Sandford Fleming, campaigned for a worldwide system of standard time zones; North American railways adopted standard time in 1883, and an international conference in 1884 chose Greenwich as the prime meridian.[^v2-i12-fleming] Factories had started earlier. The historian E. P. Thompson traced how, from the eighteenth century on, workers who had once organized their days by tasks were reorganized by the clock, the bell and the timesheet, and time became something that could be spent, wasted and stolen.[^v2-i12-thompson] Chapter 12's still arrow, measured to the minute.

Living things keep time too, and they did it long before we did. Organisms across the tree of life, from some bacteria to people, keep internal circadian clocks with a period of about a day. In mammals, the clock runs on a molecular feedback loop inside many cells: two proteins, CLOCK and BMAL1, switch on the genes for other proteins, PERIOD and CRYPTOCHROME, which slowly accumulate and then shut down their own production, until they're broken down and the cycle starts again, about twenty-four hours later. The loop was first worked out in fruit flies, where PERIOD partners with a protein called TIMELESS, work that won Jeffrey Hall, Michael Rosbash and Michael Young the Nobel Prize in 2017.[^v2-i12-circadian] A master clock in a small region of the brain, the suprachiasmatic nucleus, keeps the body's many cellular clocks in step, resetting them each day by light. Cyanobacteria do it with just three proteins, KaiA, KaiB and KaiC, and the clock keeps ticking even when the three are mixed in a test tube with a little fuel, a timekeeper without a cell.[^v2-i12-kai]

The body even keeps a clock of its own aging. In 2013, the geneticist Steve Horvath showed that chemical marks on DNA, methyl groups attached at particular sites, change so predictably with age that they can estimate a person's age from a tissue sample. Later work found that people whose "epigenetic clocks" run fast tend to face a higher risk of death.[^v2-i12-horvath] Even after death, carbon keeps the time. Cosmic rays striking the upper atmosphere make a radioactive form of carbon, carbon-14, which decays all the time, in the living and the dead alike, with a half-life of about 5,730 years. While an organism lives, it keeps replacing what decays, by eating and breathing; at death the replacing stops, and the clock starts to show. Measure how much is left in a bone, a seed or a scrap of linen, and you can tell how long ago its owner stopped breathing; Willard Libby won the 1960 Nobel Prize in Chemistry for the method.[^v2-i12-libby] It's tempting to call it a fine coincidence that this book's Carbon side should keep its time with carbon, but it's a confounder hiding in plain sight: we date life with carbon because life is made of it. The atomic tests of the 1950s and 1960s even nearly doubled the carbon-14 in the air for a while, a pulse that scientists have since used to work out when the cells in a person's body were born, and which showed that some neurons in one region of the adult human brain, the hippocampus, are renewed, though how much, and how it squares with other evidence, is still argued.[^v2-i12-bombpulse]

And the brain constructs its own present. What we experience as "now" is assembled from signals that arrive at different speeds from different senses, bound together over windows that depend on the senses and the task, sometimes spanning a few tenths of a second.[^v2-i12-present] The mind keeps time the way a newsroom keeps a story: by waiting a moment for the late reports and then publishing a coherent version.

## Time in Silicon

The successors of my father's Omega were the digital watches that sent it to the drawer, and inside them was a sliver of quartz. Quartz is piezoelectric: squeeze it, and it produces a voltage; apply a voltage, and it flexes. Cut into a tiny tuning fork and placed in a circuit, it vibrates at a precise frequency, in a watch usually 32,768 times a second, chosen because it's a power of two (2¹⁵), so a chain of fifteen simple counters, each halving the frequency, produces exactly one pulse a second.[^v2-i12-quartz] The mechanical watch had kept time with a spring, gears and a balance wheel; the digital watch keeps it by counting the vibrations of a crystal.

Most computers run on the same principle, much faster. A crystal oscillator, multiplied up electronically, produces the clock signal that marches a processor forward billions of times a second, and each tick of that clock is a cycle in which signals propagate through the logic gates of Interlude 1 and settle before the next tick reads them. Distributing that signal across a chip, so that it arrives everywhere at the same instant, is a serious engineering problem in its own right; the timing differences, called clock skew, limit how fast a chip can run. Some designers have tried to dispense with the clock altogether, in asynchronous circuits that let each part proceed when its inputs are ready, which can save power but is much harder to design and verify. Most of the world's computing still marches to a drum.

Where two clocks meet, Chapter 12's vocabulary returns in miniature, with a twist. When a signal passes from a part of a chip running on one clock to a part running on another, it can arrive just as the receiving circuit is deciding whether it saw a zero or a one. The circuit can then hang, for an unpredictable time, between the two states. Engineers call this metastability, borrowing the word from physics, though the landscape is different. Supercooled water rests in a shallow valley behind a barrier; the undecided circuit is balanced on a ridge, waiting for noise to tip it one way or the other. Designers can't eliminate it, only make it astronomically rare that an unresolved state reaches the logic downstream, by passing signals through chains of circuits that give each one time to settle.[^v2-i12-metastability]

Across networks, keeping time becomes a negotiation. Since the 1980s, computers on the internet have set their clocks with the Network Time Protocol, designed by David Mills, which exchanges timestamped messages with time servers and estimates the network's delay; on a good network it keeps machines within a few milliseconds of one another.[^v2-i12-ntp] Stock exchanges, power grids and cell networks need more, and use protocols that reach microseconds or better, or take their time directly from GPS satellites, whose clocks are corrected, as we saw, for general relativity. Interlude 5 described Leslie Lamport's insight that in a distributed system, what matters is often not the time but the order of events, which can be kept with logical clocks that never consult a physical one. Google's Spanner database went a step further: it uses atomic clocks and GPS receivers in its data centers to bound how uncertain each machine's clock is, and, alongside its replication and locking machinery, waits out that uncertainty before making a transaction visible, buying global consistency partly with a few milliseconds of patience.[^v2-i12-spanner]

Even our calendar of seconds has proved hard to keep. Because the Earth's rotation is slightly irregular, the world's official time has been adjusted, every few years since 1972, by inserting a leap second, which has crashed websites and airline systems that didn't expect a minute with sixty-one seconds. In 2022, the world's metrologists voted that, by 2035, the gap between atomic time and the Earth's rotation be allowed to grow larger, which in effect retires the leap second.[^v2-i12-leapsecond] And a different deadline looms: many systems count time as the number of seconds since the start of 1970, and those that store it in a signed 32-bit number will overflow in January 2038, a smaller cousin of the Y2K problem, quietly waiting in embedded systems that no one remembers installing.

## Bob, Through the Looking-Glass: Time as the Ordering of Change

<!-- AI draft, 2026-11-13: Bob reduced to the conjecture and extended. The conjecture line, the hidden-variables paragraph, the heat-and-budget paragraph and the closing test paragraph are the author's, unchanged; established material has moved into the main text; the previous Bob is kept in 01-chapter-relocations.md. -->
*The conjecture, in one line: Tests of Bell's inequality rule out local hidden variables under the usual assumptions; perhaps there's something hiding beneath relativity's smooth time instead, an ordering of changes from which duration and direction both emerge.*


The famous argument about hidden variables ran in one direction. Einstein suspected that quantum randomness hid a deeper, deterministic layer; Bell's theorem and the experiments that followed rule out a local layer of that kind under their standard assumptions.[^v2-i12-bell] My conjecture inverts the question. Perhaps what's hiding isn't beneath quantum mechanics, but beneath relativity: beneath the smooth, continuous time coordinate of general relativity's geometry. What if that smooth time is a coarse-grained description, the way temperature is a coarse-grained description of molecules, and underneath it there's something more granular and more relational: an ordering of changes, with duration emerging from how many changes there are, and direction from how they're arranged?

This isn't a lone idea. Leibniz argued for something like it three centuries ago, against Newton, and the frontier section met its modern relatives: Barbour's configurations, Connes and Rovelli's thermal time, Page and Wootters's clocks, and the causal sets whose slogan, order plus number equals geometry, is very nearly my conjecture in five words.

My own version adds a question I've carried for a long time: if a tick is a change, does heat make time run faster? Relativity says no; faster-moving particles' clocks run slightly slower, not faster. But there's a real physical cousin of the intuition. The Margolus–Levitin theorem shows that a quantum system can pass through distinguishable states no faster than a rate set by its average energy above its lowest state: roughly, more energy permits more changes per second.[^v2-i12-ml] A hot system, or the furnace of a star, doesn't run time faster. But it's permitted to do more distinct things per unit of time, explore more possibilities and, in that sense, make more history, though permission isn't performance: a hot system in a steady state can use none of its allowance, and heat isn't automatically work. If time at bottom is the ordering of change, then energy, in a precise sense, sets the ceiling on its budget, which connects to another idea filed from Chapter 1: energy as the gradient of possibility, with its foothold in Boltzmann's relation between energy differences and probability ratios.

<!-- AI draft, 2026-11-22, after Codex's rung 12 brief. -->
That budget lets me restate a debt from Chapter 1, if not yet pay it: why we aren't simply frozen at one spot in possibility space. The Wheeler–DeWitt equation, with no time in it, is sometimes read as saying the whole of reality is frozen. It says less than that: only that this formulation supplies no external clock. But suppose we take the stillness seriously and ask what could move us. Possibilities alone don't do it. A list of what could be has no "next" in it. To move, you'd need to know which possibilities are neighbors, how much weight each one carries and some rule for passing among them. Chapter 1's free lunch puts the neighbors on the table too, but their availability doesn't yet make us visit one. But "sooner or later you move" already assumes an order in which the chances come. So I'll add the rule out loud, as a hypothesis: the world takes the cheapest step to an adjacent possibility, and a tick is one such step. The bold word is *cheapest*, and I can't yet define it without borrowing a measure from the physics I'm trying to explain. That's the unfinished center of this conjecture, and I'd rather name it than hide it.

Notice what the step doesn't require. It doesn't require the *pattern* to change. A walk can go round and round a loop, as the hands of a watch do, and come back to where it began. We travel the search space whether or not we get anywhere, which is this interlude's physics and Chapter 12's complaint in one sentence. (A quantum stationary state, though, isn't such a walk. Its turning phase passes through no distinguishable states at all; it's the one kind of motion that takes no steps.) And when the neighbors are many, the step forks. It's tempting to call each fork an Everett branch, but a fork in a graph isn't yet a quantum branch. That takes amplitudes and decoherence, which belong to Interlude 14.

Now the two times of the main text can be set a test, at least in principle. Suppose time at bottom is a walk, one adjacent possibility after another. The hope is that duration is the *number* of steps and direction the side on which there are more places left to step: a count and a census. Neither comes free. A count isn't yet relativistic duration. Two clocks traveling different paths between the same two events record different proper times, so the steps can't be one universal sequence of simultaneous ticks. If the ordering is causal, as causal sets assume, each path would have to accumulate its own count, weighted so that it comes out path-dependent the way relativity requires. And a census isn't yet an arrow. "More places on one side" needs a measure, a boundary and a definition of which side is forward, and naming one side the future in advance would simply assume the low-entropy beginning instead of explaining it. Chapter 1's expanding ceiling on disorder helps, by keeping one side roomier, but it's a cosmological proposal, not a substitute for that beginning. So the sharpened question is this: can one underlying relation recover both a clock's path-dependent count and the statistical bias we call an arrow, without being handed a clock or an arrow first?

There's a hint that matter itself keeps a count. Chapter 1 said mass is a note, the rate at which a quantum's phase turns when it sits still, and in 2013 a group at Berkeley built a clock that tied a tick to the mass of a cesium atom, comparing atoms sent along two paths so that the difference in that turning became readable.[^v2-i12-matterclock] A rock, on this reading, is a clock nobody is reading, and nobody could read it alone: it takes a comparison to make the phase show. If the sharpened question can be answered, time would look less like a river than like a rule of the house. Nobody keeps their seat, everybody moves one chair over, and there are more chairs on one side.

<!-- End AI draft 2026-11-22. -->

If Jacobson is right that Einstein's equation is an equation of state, then the two halves of this interlude, the geometry of time and the arrow of entropy, would be one subject seen from two sides.

What would support or challenge the conjecture? Some discrete models predict tiny violations of relativity's symmetries at very high energies, which astronomers search for in light from distant gamma-ray bursts; none has been found, which constrains those models, though not discreteness itself: causal sets are built to respect relativity. A clock placed in a superposition of two heights would test how quantum coherence and proper time interact. Ordinary quantum mechanics on a curved background already predicts the result, so success there would be a foothold, not a confirmation; the conjecture would have to reproduce it without importing the clock. And a successful theory of quantum gravity, if one ever arrives, will have to say what time is when there's no smooth geometry to define it. The honest status is this: established physics says time is part of a smooth geometry that bends; serious, unconfirmed research says that geometry may be emergent; and my conjecture is that what lies beneath is an ordering of change, with energy setting its budget and entropy its direction. It fails if the cheapest-step rule, once defined, gives counts that don't depend on the path, or an arrow that points whichever way its measure is chosen; and if it can reproduce relativity and the second law only by being handed them, it's a redescription, perhaps an interesting one, but not yet an explanation. One last speculation of mine belongs here too, held more loosely still, and for now only as a question: might a black hole, the place where all of these ideas meet, preserve some symmetry the rest of the universe has broken? I can't yet say which symmetry, or of what description, and until I can, it explains nothing. If there is one, I'd look for the trouble at the center, where general relativity predicts a singularity, rather than at the horizon, which a falling observer would cross without noticing, so long as the black hole is big enough that its tides there are gentle.

![](../assets/shared/separator.png)

> ***Mneme:** I remember a civilization that moved every day and never changed its hour.*
>
> ***Logos:** Time never stopped for it. Clocks don't stop; they only measure the paths we take.*
>
> ***Mneme:** Then why did nothing move?*
>
> ***Logos:** Because ticking isn't change. A clock counts motion. Only a new arrangement counts as history.*
>
> ***Both:** The hour is set by what we change, not by how fast we run.*


<!-- SOURCE NOTES: verify each before print. -->

[^v2-i12-newton]: Isaac Newton, *Philosophiæ Naturalis Principia Mathematica* (1687), Scholium to the Definitions, in the [1729 English translation by Andrew Motte](https://emend.press/principia.html#scholium), spelling and capitalization modernized.

[^v2-i12-leibniz]: Gottfried Wilhelm Leibniz, correspondence with Samuel Clarke (1715–1716).

[^v2-i12-mm]: Albert A. Michelson and Edward W. Morley, "[On the Relative Motion of the Earth and the Luminiferous Ether](https://doi.org/10.2475/ajs.s3-34.203.333)" (1887), *American Journal of Science* 34: 333–345.

[^v2-i12-muons]: See, e.g., David H. Frisch and James H. Smith, "[Measurement of the Relativistic Time Dilation Using μ-Mesons](https://doi.org/10.1119/1.1969508)" (1963), *American Journal of Physics* 31: 342–355.

[^v2-i12-happiest]: Einstein recalled the 1907 thought in his 1920 manuscript, “Fundamental Ideas and Methods of the Theory of Relativity, Presented in Their Development,” *Collected Papers*, vol. 7, doc. 31; see also Abraham Pais, *Subtle Is the Lord* (1982). The [quoted passage reproduced by Lawrence Berkeley Laboratory](https://aether.lbl.gov/www/classes/p10/gr/Thehappiestthoughtofmylife.html) describes a freely falling observer, not a witnessed accident.

[^v2-i12-microscope]: Pierre Touboul et al. (MICROSCOPE Collaboration), "[MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle](https://doi.org/10.1103/physrevlett.129.121102)" (2022), *Physical Review Letters* 129: 121102.

[^v2-i12-efe]: Albert Einstein, "Die Feldgleichungen der Gravitation" (1915), *Sitzungsberichte der Preußischen Akademie der Wissenschaften*: 844–847; the cosmological constant was added in 1917.

[^v2-i12-wheeler]: John Archibald Wheeler with Kenneth Ford, *Geons, Black Holes, and Quantum Foam* (1998). The “biggest blunder” remark is reported by George Gamow in *My World Line* (1970), not documented here as a directly recorded statement by Einstein.

[^v2-i12-poundrebka]: R. V. Pound and G. A. Rebka Jr., "[Apparent Weight of Photons](https://doi.org/10.1103/physrevlett.4.337)" (1960), *Physical Review Letters* 4: 337–341.

[^v2-i12-hafele]: J. C. Hafele and R. E. Keating, "[Around-the-World Atomic Clocks: Predicted Relativistic Time Gains](https://doi.org/10.1126/science.177.4044.166)" and "[Observed Relativistic Time Gains](https://doi.org/10.1126/science.177.4044.168)" (1972), *Science* 177: 166–168 and 168–170. The flights occurred in October 1971.

[^v2-i12-gps]: Neil Ashby, "[Relativity in the Global Positioning System](https://doi.org/10.12942/lrr-2003-1)" (2003), *Living Reviews in Relativity* 6: 1.

[^v2-i12-optical]: C. W. Chou et al., "[Optical Clocks and Relativity](https://doi.org/10.1126/science.1192720)" (2010), *Science* 329: 1630–1633 (a height difference of about 33 centimeters); Tobias Bothwell et al., "[Resolving the gravitational redshift across a millimetre-scale atomic sample](https://doi.org/10.1038/s41586-021-04349-7)" (2022), *Nature* 602: 420–424.

[^v2-i12-ligo]: B. P. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "[Observation of Gravitational Waves from a Binary Black Hole Merger](https://doi.org/10.1103/physrevlett.116.061102)" (2016), *Physical Review Letters* 116: 061102.

[^v2-i12-planck]: Planck Collaboration, "[Planck 2018 results. VI. Cosmological parameters](https://doi.org/10.1051/0004-6361/201833910)" (2020), *Astronomy & Astrophysics* 641: A6.

[^v2-i12-godel]: Kurt Gödel, "[An Example of a New Type of Cosmological Solutions of Einstein's Field Equations of Gravitation](https://doi.org/10.1103/revmodphys.21.447)" (1949), *Reviews of Modern Physics* 21: 447–450.

[^v2-i12-wdw]: Bryce S. DeWitt, "[Quantum Theory of Gravity. I. The Canonical Theory](https://doi.org/10.1103/physrev.160.1113)" (1967), *Physical Review* 160: 1113–1148.

[^v2-i12-pagewootters]: Don N. Page and William K. Wootters, "[Evolution without evolution: Dynamics described by stationary observables](https://doi.org/10.1103/physrevd.27.2885)" (1983), *Physical Review D* 27: 2885–2892.

[^v2-i12-moreva]: Ekaterina Moreva et al., "[Time from quantum entanglement: an experimental illustration](https://doi.org/10.1103/physreva.89.052122)" (2014), *Physical Review A* 89: 052122.

[^v2-i12-superposedclock]: For example, Magdalena Zych et al., "[Quantum interferometric visibility as a witness of general relativistic proper time](https://doi.org/10.1038/ncomms1498)" (2011), *Nature Communications* 2: 505. The proposal treats internal clock evolution on a classical curved spacetime; it does not require a full quantum theory of gravity. <!-- Print check: update experimental status separately from the frozen diagnostic frame. -->

[^v2-i12-timecrystal]: Frank Wilczek, "[Quantum Time Crystals](https://doi.org/10.1103/physrevlett.109.160401)" (2012), *Physical Review Letters* 109: 160401; J. Zhang et al., "[Observation of a discrete time crystal](https://doi.org/10.1038/nature21413)" (2017), *Nature* 543: 217–220; Soonwon Choi et al., "[Observation of discrete time-crystalline order in a disordered dipolar many-body system](https://doi.org/10.1038/nature21426)" (2017), *Nature* 543: 221–225.

[^v2-i12-pta]: Gabriella Agazie et al. (NANOGrav Collaboration), "[The NANOGrav 15 yr Data Set: Evidence for a Gravitational-wave Background](https://doi.org/10.3847/2041-8213/acdac6)" (2023), *Astrophysical Journal Letters* 951: L8, with simultaneous results from other pulsar timing arrays.

[^v2-i12-second]: [BIPM, SI Brochure](https://www.bipm.org/en/publications/si-brochure), definition of the second: the unperturbed ground-state hyperfine transition frequency of cesium-133 is exactly 9,192,631,770 Hz. The [optical-redefinition programme](https://www.bipm.org/en/redefinition-second) seeks continuity of the unit with improved realization; its schedule depends on agreed readiness criteria. <!-- Print check: confirm the programme timetable; keep later decisions distinct from Volume II's diagnostic date. -->

[^v2-i12-pasthypothesis]: David Z. Albert, *Time and Chance* (2000); see also Sean Carroll, *From Eternity to Here* (2010).

[^v2-i12-penrose]: Roger Penrose, *The Emperor's New Mind* (1989) and *The Road to Reality* (2004), on the Weyl curvature hypothesis.

[^v2-i12-cronin]: J. H. Christenson, J. W. Cronin, V. L. Fitch and R. Turlay, "[Evidence for the 2π Decay of the K₂⁰ Meson](https://doi.org/10.1103/physrevlett.13.138)" (1964), *Physical Review Letters* 13: 138–140. The CPT theorem assumes a local, Lorentz-invariant, unitary quantum field theory; the inference to T violation is conditional on CPT.

[^v2-i12-babar]: J. P. Lees et al. (BaBar Collaboration), "[Observation of Time-Reversal Violation in the B⁰ Meson System](https://doi.org/10.1103/physrevlett.109.211801)" (2012), *Physical Review Letters* 109: 211801.

[^v2-i12-harrison]: Dava Sobel, *Longitude* (1995). Huygens devised his pendulum clock in 1656; Salomon Coster made clocks to the design in 1657 (see the [Science Museum Group collection record](https://collection.sciencemuseumgroup.org.uk/objects/co1031/early-pendulum-clock-by-salomon-coster-c-1657-spring-driven-pendulum-clocks-verge-escapements)); Harrison's H4 was tested at sea in 1761–1762.

[^v2-i12-fleming]: North American railways adopted standard time on 18 November 1883; the International Meridian Conference met in Washington in October 1884.

[^v2-i12-thompson]: E. P. Thompson, "[Time, Work-Discipline, and Industrial Capitalism](https://doi.org/10.1093/past/38.1.56)" (1967), *Past & Present* 38: 56–97.

[^v2-i12-circadian]: [Nobel Prize in Physiology or Medicine 2017, scientific background](https://www.nobelprize.org/prizes/medicine/2017/advanced-information/) (Jeffrey C. Hall, Michael Rosbash and Michael W. Young), for work in *Drosophila* on PERIOD and TIMELESS; the CLOCK/BMAL1–PER/CRY loop described in the text is the mammalian version.

[^v2-i12-kai]: Masato Nakajima et al., "[Reconstitution of Circadian Oscillation of Cyanobacterial KaiC Phosphorylation in Vitro](https://doi.org/10.1126/science.1108451)" (2005), *Science* 308: 414–415.

[^v2-i12-horvath]: Steve Horvath, "[DNA methylation age of human tissues and cell types](https://doi.org/10.1186/gb-2013-14-10-r115)" (2013), *Genome Biology* 14: R115. On mortality, see, e.g., Riccardo E. Marioni et al., "[DNA methylation age of blood predicts all-cause mortality in later life](https://doi.org/10.1186/s13059-015-0584-6)" (2015), *Genome Biology* 16: 25. <!--Second source AI-added 2026-11-22; to be verified. Verified at adoption 2026-11-22; see the rung 12 source audit. -->

[^v2-i12-quartz]: The first quartz wristwatch, Seiko's Astron, went on sale in 1969.

[^v2-i12-ntp]: David L. Mills, [RFC 958](https://www.rfc-editor.org/rfc/rfc958) (1985) and later versions of the Network Time Protocol; the Precision Time Protocol is IEEE 1588.

[^v2-i12-spanner]: James C. Corbett et al., "[Spanner: Google's Globally-Distributed Database](https://research.google.com/archive/spanner-osdi2012.pdf)" (2012), OSDI.

[^v2-i12-leapsecond]: [Resolution 4 of the 27th General Conference on Weights and Measures](https://www.bipm.org/en/cgpm-2022/resolution-4) (November 2022) calls for increasing the permitted UT1–UTC difference in or before 2035. This is the 2022 decision, not a claim that UTC ceased using leap seconds then.

[^v2-i12-barbour]: Julian Barbour, *The End of Time* (1999).

[^v2-i12-thermaltime]: Alain Connes and Carlo Rovelli, "[Von Neumann algebra automorphisms and time-thermodynamics relation in generally covariant quantum theories](https://doi.org/10.1088/0264-9381/11/12/007)" (1994), *Classical and Quantum Gravity* 11: 2899–2917; Carlo Rovelli, *The Order of Time* (2018).

[^v2-i12-causalsets]: Luca Bombelli, Joohan Lee, David Meyer and Rafael D. Sorkin, "[Space-time as a causal set](https://doi.org/10.1103/physrevlett.59.521)" (1987), *Physical Review Letters* 59: 521–524.

[^v2-i12-ml]: Norman Margolus and Lev B. Levitin, "[The maximum speed of dynamical evolution](https://doi.org/10.1016/s0167-2789(98)00054-2)" (1998), *Physica D* 120: 188–195.

[^v2-i12-jacobson]: Ted Jacobson, "[Thermodynamics of Spacetime: The Einstein Equation of State](https://doi.org/10.1103/physrevlett.75.1260)" (1995), *Physical Review Letters* 75: 1260–1263.

[^v2-i12-libby]: [Nobel Prize in Chemistry 1960](https://www.nobelprize.org/prizes/chemistry/1960/summary/) (Willard F. Libby). The commonly used half-life of carbon-14 is about 5,730 years.

[^v2-i12-bombpulse]: Kirsty L. Spalding et al., "[Retrospective Birth Dating of Cells in Humans](https://doi.org/10.1016/j.cell.2005.04.028)" (2005), *Cell* 122: 133–143; Kirsty L. Spalding et al., "[Dynamics of Hippocampal Neurogenesis in Adult Humans](https://doi.org/10.1016/j.cell.2013.05.002)" (2013), *Cell* 153: 1219–1227.

<!-- NEW SOURCE NOTES, AI draft 2026-11-13; given from memory, to be verified. -->

[^v2-i12-fourvelocity]: The statement is that the four-velocity of any massive object has fixed magnitude *c*; see Edwin F. Taylor and John Archibald Wheeler, *Spacetime Physics*, 2nd ed. (1992), and, for the popular form used here, Brian Greene, *The Elegant Universe* (1999), ch. 2. "Motion through time" is a way of reading the geometry, not an additional physical claim.

[^v2-i12-planckscale]: The black-hole argument for a minimum measurable length is heuristic; see Sabine Hossenfelder, "[Minimal Length Scale Scenarios for Quantum Gravity](https://doi.org/10.12942/lrr-2013-2)" (2013), *Living Reviews in Relativity* 16: 2. A further technical obstacle, not discussed in the text, is that general relativity treated as an ordinary quantum field theory is not renormalizable.

[^v2-i12-clockcost]: Paul Erker et al., "[Autonomous Quantum Clocks: Does Thermodynamics Limit Our Ability to Measure Time?](https://doi.org/10.1103/physrevx.7.031022)" (2017), *Physical Review X* 7: 031022; A. N. Pearson et al., "[Measuring the Thermodynamic Cost of Timekeeping](https://doi.org/10.1103/physrevx.11.021029)" (2021), *Physical Review X* 11: 021029. The accuracy–entropy tradeoff has been shown for particular models and measured in a classical membrane clock; it is not a universal law for every clock, and dissipation by an escapement does not by itself make every counting step a logically irreversible erasure.

[^v2-i12-meier]: Florian Meier et al., "[Precision is not limited by the second law of thermodynamics](https://www.nature.com/articles/s41567-025-02929-2)" (2025), *Nature Physics* 21: 1147–1152; [preprint](https://arxiv.org/abs/2407.07948). A theoretical model of an autonomous many-body quantum clock whose precision scales exponentially with entropy dissipation through coherent transport; it does not violate the second law. <!--Added 2026-11-22 at Codex's suggestion. Verified at adoption 2026-11-22; see the rung 12 source audit. -->

[^v2-i12-energy]: Emmy Noether, "[Invariante Variationsprobleme](https://arxiv.org/abs/physics/0503066)" (1918; linked English translation), *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen*: 235–257. Local stress-energy balance is $\nabla_\mu T^{\mu\nu}=0$; it does not by itself provide a coordinate-independent conserved energy for a finite region or the universe. See Charles W. Misner, Kip S. Thorne and John Archibald Wheeler, *Gravitation* (1973), ch. 20, especially §20.4 on why gravitational energy cannot be localized. A suitable timelike symmetry can supply a conserved energy; generic expanding cosmologies lack that global symmetry. This does not mean that their fundamental laws change. <!-- AI-added 2026-11-22; bibliographic and mechanism repair checked at adoption. Original verification request archived in the incoming source snapshot. -->

[^v2-i12-tolman]: Richard C. Tolman and Paul Ehrenfest, "[Temperature Equilibrium in a Static Gravitational Field](https://doi.org/10.1103/physrev.36.1791)" (1930), *Physical Review* 36: 1791–1798. Near Earth's surface the fractional temperature gradient is about $g\Delta h/c^2$, roughly $10^{-16}$ per metre: extremely small, though not forbidden to measurement in principle. The effect follows from general relativity and thermodynamics taken together.

[^v2-i12-hawkingtemp]: S. W. Hawking, "[Particle Creation by Black Holes](https://doi.org/10.1007/bf02345020)" (1975), *Communications in Mathematical Physics* 43: 199–220. For a black hole of the Sun's mass the temperature is about sixty billionths of a kelvin. A microscopic count of black-hole entropy exists only for special cases in string theory: Andrew Strominger and Cumrun Vafa, "[Microscopic Origin of the Bekenstein–Hawking Entropy](https://doi.org/10.1016/0370-2693(96)00345-0)" (1996), *Physics Letters B* 379: 99–104. The sound-wave comparison is Jacobson's own, in the paper cited in the next note.

[^v2-i12-stationary]: Richard P. Feynman, Robert B. Leighton and Matthew Sands, [*The Feynman Lectures on Physics*, vol. III, ch. 7, "The Dependence of Amplitudes on Time"](https://www.feynmanlectures.caltech.edu/III_07.html). The stationary-state and energy-diagonal-mixture statements assume an isolated system with a time-independent Hamiltonian. Zero-point motion follows from the uncertainty principle, and the unattainability of absolute zero is the third law of thermodynamics.

[^v2-i12-matterclock]: Shau-Yu Lan et al., "[A Clock Directly Linking Time to a Particle's Mass](https://doi.org/10.1126/science.1230767)" (2013), *Science* 339: 554–557. The interpretation of a massive particle as a clock ticking at its Compton frequency is debated; the conjecture built on it here is the author's.

[^v2-i12-present]: David M. Eagleman, "[Human time perception and its illusions](https://doi.org/10.1016/j.conb.2008.06.002)" (2008), *Current Opinion in Neurobiology* 18: 131–136, especially temporal order and simultaneity. Perceptual binding intervals depend on modality and task; this is not a single clock or fixed universal window.

[^v2-i12-metastability]: [Toshiba, “Metastability”](https://toshiba.semicon-storage.com/eu/semiconductor/knowledge/e-learning/cmos-logic-usage-considerations/usage-11.html), CMOS logic usage considerations. Synchronizers reduce the probability that metastability remains unresolved at the next sampling stage; they do not guarantee a finite resolution time.

[^v2-i12-bell]: B. Hensen et al., "[Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres](https://doi.org/10.1038/nature15759)" (2015), *Nature* 526: 682–686. Bell tests constrain locally causal hidden-variable explanations, assuming measurement-setting independence and the other experimental conditions. They do not rule out all deterministic interpretations.

<!-- Figure source: Hamilton and Lisle, The river model of black holes (2008), https://doi.org/10.1119/1.2830526. Horizon figure uses local radial null slopes in ingoing Painleve–Gullstrand coordinates; see numerical checks in the rung 12 adoption packet. -->
