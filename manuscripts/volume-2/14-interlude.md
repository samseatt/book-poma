![](../assets/shared/interlude-gear.png)

<!-- Codex diagnostic and narrative pass, 2026-12-08. Local revisions recorded in work/volume-2-drafting/diagnostic-upgrade-2026-12-08/. -->

<!-- AI-assisted: drafted from Sam's account of his quantum talks and the new plan; awaiting Sam's pass. Diagram requests for Codex are marked DIAGRAM. -->

INTERLUDE 14

# Hidden Structure

*The Quantum World and the Machines It Makes*

*QUANTUM*

The first slide was a joke at my own expense. Five of the founders of quantum mechanics (Bohr, Planck, Pauli, Heisenberg and Schrödinger) stared out from their old photographs with the intensity of men who had just watched classical physics collapse, and among them, I'd placed a picture of myself, relaxed, unshocked, in sunglasses. Above us all, in very large letters, ran Niels Bohr's warning: "Anyone who is not shocked by quantum theory has not understood it."[^v2-i14-bohrquote] On the next slide, I quietly removed my picture.

That was more than a decade ago, in the first of two talks on quantum mechanics I gave to a small, friendly group of about fifteen people, many of them friends. It was the kind of audience that keeps a speaker honest: a couple each of physicists, biologists, computer scientists and neuroscientists, and several people from outside the sciences altogether. I had to prepare for both kinds of hard question, the sharp ones and the naive ones, and I couldn't afford to bore either half of the room.

My plan for the first talk was to throw the whole bag at them, made easy: show and tell, but with depth. I opened with a video of the double-slit experiment, to give everyone the shiver it deserves, and then deliberately took some of the mystery away, showing how decoherence explains why the strange, wavelike behavior of particles gives way to ordinary, predictable behavior, without any need for a conscious observer. I wanted them to see quantum mechanics as matter-of-fact: not otherworldly, just different from what we're used to. Then I worked through the building blocks, with as much humor and as many illustrations as I could manage, from quantization and the photoelectric effect to the Schrödinger equation, which I broke down and even derived, because I wanted it demystified on the way to the Born rule, and on to entanglement, Bell's theorem and the measurement problem. I'd planned to keep interpretation out of it, and mention the main interpretations only briefly at the end.

The audience had other ideas. Almost no one was interested in my careful demystification of the Schrödinger equation. Nearly everyone wanted to talk about the interpretations, about what it all *means*, and their questions consumed the time I'd set aside for the rest. It was clear a second talk would be needed.

So I gave one, on interpretation and philosophy, to a room in which about half the faces had changed. That meant a quick build-up for the newcomers, and I planned to run through the wave equation briskly on my way to the good part: a journey down the grain of the universe, from galaxies to cats to quarks, then the wave function and what it might be, Plato's cave, Wheeler's delayed choice, Zeno's arrow and the quantum Zeno effect. This time, a young physics major, who hadn't been at the first talk, stopped me at the Schrödinger equation and wouldn't let me go. Question after question, he wanted the mechanism, and he took most of the time I'd planned for the meaning. I ended the talk early, at a manageable philosophical chunk, left the denser theories of unification for another day and gave the rest of the time to questions and discussion. I closed with a line, from Murray Gell-Mann paraphrasing Bohr, to the effect that anyone who can think about quantum physics without getting dizzy hasn't understood it.

What I remember most is what went wrong. When I talked about mechanism, the room wanted interpretation. When I talked about interpretation, someone wanted mechanism. Each half of the subject kept calling for the other, and neither was satisfying alone. Only later did I notice how quantum that was. Bohr had a name for it, complementarity: two descriptions that can't be used at the same time, yet are both needed for a complete account. My audience had enacted it.

This interlude follows those talks: first the mechanism, then the meaning, and then the third talk I planned and never gave, on what quantum mechanics lets us build. And it follows Chapter 14's buried arrowhead to the one place in modern knowledge where hidden structure stopped being a metaphor and became a law.

## The First Talk: Mechanism

### Possibilities that interfere

Chapter 14 recalled how classical physics cracked at its edges around 1900: in the glow of hot objects, the colors of atoms and light that knocked electrons out of metals. The repair was quantum mechanics, and at its heart is a departure from classical probability. Quantum physics doesn't assign probabilities to outcomes directly. It assigns **amplitudes**, which are complex numbers, and probabilities come from them.

The double-slit experiment shows why. Fire electrons, one at a time, at a barrier with two narrow slits, and record where each lands on a screen behind it. Each electron arrives as a single dot, like a particle. But after thousands have arrived, the dots form a pattern of bright and dark stripes, the interference pattern of a wave, even though no two electrons were ever in the apparatus at the same time. Close one slit, and the stripes disappear.

<!-- DIAGRAM (greyscale): The double-slit experiment. Left: an electron source. Center: a barrier with two slits. Right: a screen showing (top) individual dots accumulating, and (bottom) the resulting interference fringes. A small inset compares the pattern with one slit closed (a single broad hump). -->

![An electron source and two slits feed a screen of individual simulated detections; accumulated counts follow an interference distribution.](assets/14-interlude/double-slit.svg)

*Figure I14.1 — Dots first, stripes later. Illustrative detections sampled from a two-slit far-field distribution; the curves compare coherent paths, path information retained, and one slit alone. These are calculated patterns, not experimental data.*

The quantum description is this. Each path an electron could take, through the left slit or the right, has an amplitude, $\psi_L$ or $\psi_R$. When both paths are open, the amplitudes add, and the probability of the electron arriving at a given point is the squared size of the sum:

$$P = |\psi_L + \psi_R|^2 = |\psi_L|^2 + |\psi_R|^2 + 2\,\mathrm{Re}(\psi_L^{*}\psi_R)$$

The first two terms are what you'd expect if each electron went through one slit or the other: the sum of two separate probabilities. The third is the interference term. Because amplitudes are complex numbers, with a size and a phase, that term can be positive or negative: where the two paths' phases agree, the probability is enhanced; where they're opposite, the two possibilities cancel, and no electron ever lands there, although each slit alone would have sent some. That's the whole mystery, in one line of algebra. Possibilities, in quantum mechanics, don't simply add. They interfere.

### The state of a system

A quantum system has a **state**, and a pure state is written as a vector, |ψ⟩, in an abstract space called a Hilbert space. For the sharp measurements considered here, the distinct outcomes correspond to orthogonal directions or subspaces, and the state can point partway along several of them at once. That's **superposition**: a state such as

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$$

isn't a system secretly in state 0 or state 1 that we haven't checked yet. It's a definite state of its own, which, if measured, will be found as 0 with probability |α|² and as 1 with probability |β|². That rule, connecting amplitudes to the probabilities of measured outcomes, is the **Born rule**, proposed by Max Born in 1926.[^v2-i14-born] It's the bridge between the mathematics and the laboratory, and remarkably, it's essentially forced: in 1957, the mathematician Andrew Gleason proved that, in Hilbert spaces of dimension three or more, the Born rule is the only way to assign probabilities consistently across all the possible measurement bases.[^v2-i14-gleason]

### How states change

Between measurements, a quantum state evolves smoothly and deterministically, according to the equation Erwin Schrödinger published in 1926:

$$i\hbar\,\frac{\partial}{\partial t}|\psi\rangle = \hat{H}|\psi\rangle$$

It looks forbidding, but it grew from something familiar. For a closed classical system whose laws have no explicit time dependence, total energy is conserved, and it's represented by a quantity called the **Hamiltonian**, after the Irish mathematician William Rowan Hamilton: in the simple particle model here, the sum of the kinetic energy, *T*, the energy of motion, and the potential energy, *V*, the energy stored in position, as in a stretched spring or a raised weight. For a single particle of mass *m* and momentum *p*,

$$H = T + V = \frac{p^2}{2m} + V(x) = E$$

Schrödinger's insight was to make this classical bookkeeping act on a wave. Louis de Broglie had proposed that a particle with momentum *p* and energy *E* behaves like a wave whose wavelength is set by its momentum and whose frequency is set by its energy. For such a wave, taking its rate of change in space pulls out its momentum, and taking its rate of change in time pulls out its energy. So Schrödinger replaced the classical quantities with operations on the wave, momentum with a derivative in space and energy with a derivative in time:

$$p \to -i\hbar\,\frac{\partial}{\partial x}, \qquad E \to i\hbar\,\frac{\partial}{\partial t}$$

Substitute those into H = E, let both sides act on the wave ψ, and the classical statement that energy is kinetic plus potential becomes his equation:

$$i\hbar\,\frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m}\,\frac{\partial^2 \psi}{\partial x^2} + V(x)\,\psi$$

The left side is the energy, read off from how the wave changes in time; the right side is the kinetic energy, read off from how sharply the wave curves in space, plus the potential energy, read off from where the wave is. This isn't a derivation from deeper principles, which is part of what makes the equation remarkable: it was an inspired guess, and it worked. Written compactly, with Ĥ standing for the whole energy operator on the right, it's the line above.

Read the compact form from right to left. Ĥ, the Hamiltonian, describes the system's energy: its kinetic energy and the forces acting on it. The equation says that the energy determines how the state changes in time: ∂|ψ⟩/∂t is the rate of change of the state, ħ is Planck's constant divided by 2π, setting the scale at which quantum effects matter, and *i*, the square root of minus one, is what makes the change a rotation of phase rather than a growth or a decay. For a time-independent Hamiltonian, a state of definite energy doesn't change in any measurable way at all; only its phase turns, at a rate proportional to its energy, like the hand of a clock. Everything that happens in quantum mechanics happens through the interference of such turning phases. (It's also the connection to Interlude 12's Margolus–Levitin bound: more mean energy above the ground state permits a higher speed ceiling for distinguishable change; it doesn't force the state to change.)

The equation is entirely deterministic. Given the state now, it fixes the state at every later time. The randomness of quantum mechanics enters only at measurement, through the Born rule. That split, between smooth, deterministic evolution and random, abrupt measurement, is where the second talk's questions begin.

<!-- AI draft, 2026-11-12. -->
### Every path at once

There's a second way to write the whole theory, and it answers a question Chapter 1 left hanging. That chapter said the deepest instruction in physics is the action: for any path a thing might take, add up its energy of motion minus its stored energy along the way, and the path actually taken is the one where that sum, *S*, holds steady under small nudges. A baseball's parabola, it said, persists as a given. It didn't say why.

Richard Feynman's answer, worked out in the 1940s, is that the baseball doesn't pick. To get the amplitude for something to go from A to B, add a contribution from every conceivable route, sensible or absurd. Each contribution is a little arrow of the same length, and its angle is that route's action counted in units of Planck's constant:[^v2-i14-pathintegral]

$$\langle B|A\rangle = \sum_{\text{all paths}} e^{\,iS[\text{path}]/\hbar}$$

It's the double slit with the barrier removed and every point in space made a slit. Now do the arithmetic for the baseball. For an ordinary throw, its action can be a few hundred joule-seconds, and ħ is about 10⁻³⁴, so *S*/ħ is a number of order 10³⁶. Nudge a wild path slightly, and its arrow spins around billions of times; the arrows of neighboring wild paths point every which way and cancel. Only near one path does a nudge leave the angle almost unchanged, so the neighbors point together and add up. That is the path where

$$\delta S = 0$$

and it's the parabola. At every point of its flight the ball had an infinity of ways to deviate, and every one of them is in the sum. They just vote each other out. For an electron in a suitable apparatus, differences in *S*/ħ between relevant paths can be small, the cancellation is incomplete, and the "paths not taken" show up as stripes on a screen.

So the classical world isn't a separate regime with its own laws. It's the place where adjacent possibilities line up. Murray Gell-Mann liked to summarize the quantum attitude as "everything not forbidden is compulsory." The path sum is that attitude written as an equation, and it gives the same predictions as Schrödinger's. It has one more property that Bob will lean on. Where an imaginary-time rotation gives a positive measure, the spinning arrows turn into plain weights; the quantum sum over histories takes the statistical form of Chapter 12, with action over ħ where energy over temperature sat. Physicists use the twinship daily as a calculating device.
<!-- End AI draft 2026-11-12. -->

### Why the world is grainy

The *quantum* in quantum mechanics, the discreteness, follows from the wave description, and the drawer for this book holds a picture of it that is exact rather than metaphorical. A guitar string fixed at both ends can't vibrate at just any frequency, only at those that fit a whole number of half-waves between the ends: the fundamental and its overtones. Confine a wave, and it can take only certain shapes. An electron bound to an atom is a confined wave, and so its energy can take only certain values; when it drops from one allowed energy to another, it emits light of exactly the corresponding color, which is why each element has its own fingerprint of spectral lines. The orbitals of chemistry, the s, p, d and f shapes, are the standing waves of an electron held by a nucleus. Quantization is what possibility looks like when it's bounded.[^v2-i14-confinement]

And waves bring one more consequence: a trade-off between position and momentum. A wave sharply concentrated in one place must be built from many wavelengths, and wavelength, for a quantum particle, determines momentum. So the more precisely a state pins down position, the less precisely it can pin down momentum, and vice versa, a limit Werner Heisenberg expressed in 1927:

$$\Delta x\,\Delta p \ge \frac{\hbar}{2}$$

This isn't a statement about clumsy instruments disturbing what they measure, though measurement does disturb. It's a statement about what a state can be: there's no state with both a precise position and a precise momentum, any more than there's a musical note with both a precise pitch and a precise moment in time. Even empty space, as a consequence, can't have its fields pinned at exactly zero: measured, they show a spread around it, the vacuum's zero-point fluctuations, with effects you can measure, such as the faint Casimir force between two close metal plates.


### Entanglement

So far, we've described one particle at a time. Quantum mechanics becomes strangest with two. The state of a pair of particles lives in a combined space, and most of the states in that space can't be described as "this particle is in this state, and that particle is in that one." Consider two qubits, each of which can be found as 0 or 1, prepared in the state

$$|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$$

Measure either one, and you get 0 or 1 at random, each half the time. Measured in that same 0/1 basis, the two results always agree: if the first is 0, so is the second, however far apart the particles have traveled. Neither particle has a pure state of its own; only the pair does. This is **entanglement**, and the state above, one of four standard maximally entangled states named for John Bell, is the elementary unit of it.

Agreement alone isn't mysterious. If I put a red card in one envelope and a blue card in another, mix them up and mail them to opposite ends of the Earth, opening one tells you instantly what's in the other. The cards had their colors all along. In 1935, Einstein, Boris Podolsky and Nathan Rosen argued that quantum correlations must be like that: if measuring one particle lets you predict the other's result with certainty, without disturbing it, then the second particle must have carried that result all along, as an element of reality the theory leaves out. Quantum mechanics, they concluded, is incomplete.[^v2-i14-epr] Chapter 14 recalled the sequel. For thirty years, the question seemed to be a matter of philosophical taste, until John Bell showed in 1964 that it could be tested.

Here's the test, in the form John Clauser, Michael Horne, Abner Shimony and Richard Holt gave it in 1969.[^v2-i14-chsh] Two experimenters, Alice and Bob (physics has used those names for decades, long before this book borrowed them), each receive one particle of an entangled pair. Each, at random, chooses one of two measurement settings: Alice *a* or *a′*, Bob *b* or *b′*. Each records a result of +1 or −1. Over many runs, they compute the average product of their results for each combination of settings, E(a,b) and so on, and then the combination

$$S = E(a,b) + E(a,b') + E(a',b) - E(a',b')$$

If each particle carries its answers with it, as the cards carry their colors, and if neither experimenter's choice can influence the other's result, and if the settings are statistically independent of those hidden instructions, then a few lines of algebra show that S can never exceed 2 in size. That's Bell's inequality, and it also holds for locally causal models with probabilistic instructions, however clever. Quantum mechanics predicts that, for well-chosen settings, S can reach 2√2, about 2.83.[^v2-i14-tsirelson] The difference isn't a matter of interpretation. It's a number on a lab bench.

<!-- DIAGRAM (greyscale): The CHSH experiment. A central source sends entangled particles left and right. On each side, a detector with a two-position switch (a / a′ on the left, b / b′ on the right) and two outputs (+1, −1). Beneath, a number line from 0 to 3 marking "local hidden variables: at most 2" and "quantum mechanics: up to 2√2 ≈ 2.83," with experimental results clustered near the quantum value. -->

<!-- DIAGRAM implementation, 2026-11-22: the original request above is preserved; one sourced Hensen et al. result replaces the proposed unsourced cluster near 2√2. -->

![A Bell-test source supplies two independently selected measurements; a scale compares the local bound, one measured result and the quantum limit.](assets/14-interlude/chsh.svg)

*Figure I14.2 — A bound that nature can cross. The example is Hensen et al.’s 2015 result, S = 2.42 ± 0.20, not the ideal quantum limit. The local bound assumes both local causality and independence of settings from hidden variables.*

Clauser and Stuart Freedman made the first test in 1972; Alain Aspect and his colleagues, in Paris, made more decisive ones in 1982, switching the settings while the particles were in flight. In 2015, three groups, in Delft, Vienna and Boulder, closed the last major loopholes in the same experiments.[^v2-i14-loopholefree] The results violate Bell's inequality, by the amount quantum mechanics predicts. Clauser, Aspect and Anton Zeilinger shared the 2022 Nobel Prize in Physics.

What exactly has been ruled out deserves precision. Not randomness, and not hidden variables of every kind, but local causality together with statistical independence between the settings and the variables that would explain the results. Prewritten answers are the simplest illustration, not a separate assumption that randomness can rescue. At least one part of that combination must go. And yet entanglement can't be used to send a message faster than light: each experimenter alone sees only random results, and the correlation appears only when the two lists are brought together, by ordinary means.[^v2-i14-nosignal] Quantum mechanics manages to be nonlocal in its correlations while remaining perfectly well behaved in its signals.

<!-- AI draft, 2026-11-13. -->
Chapter 14's vocabulary fits this better than physics' own. The red and blue cards are a *confounder*: a common cause, set at the source, which explains the correlation without either envelope influencing the other. Hans Reichenbach made it a principle in the 1950s: where two things are correlated and neither causes the other, look for the cause they share.[^v2-i14-reichenbach] Bell's theorem is the discovery that nature contains correlations with no local common cause. When two physicists fed the experimental statistics into Judea Pearl's causal machinery, they found that any classical causal diagram able to reproduce them has to be fine-tuned, its numbers adjusted just so, to hide an influence that would otherwise show.[^v2-i14-finetuning] At this depth, the undercity isn't a hidden layer of the usual kind.

One refuge remains for a determined believer in hidden instructions, and it is the grandest confounder ever proposed. Perhaps the experimenters' "random" choices of setting and the particles' properties share a common cause far back in the past, so the choices were never free. To squeeze that possibility, a 2018 experiment took its settings from the color of light arriving from two quasars on opposite sides of the sky, light that had set out billions of years ago. In another, a hundred thousand volunteers around the world supplied the choices by tapping at a video game.[^v2-i14-cosmicbell] Bell's inequality was violated all the same. A conspiracy remains logically possible. Under the quasar experiment's assumptions, that shared cause would have to reach back before the Earth existed.

### The answer depends on the questionnaire

Bell's result needs two distant particles. A quieter theorem, proved by Simon Kochen and Ernst Specker in 1967 and by Bell himself, needs only one system. It says you can't assign definite answers in advance to all the questions you might put to a quantum system, if each answer is to be the same whichever other compatible questions are asked alongside it.[^v2-i14-ks] What a measurement returns can depend on the company it's asked in. Physicists call this contextuality, and it has gone from a philosopher's curiosity to an engineer's resource: in 2014 it was identified as the ingredient that gives one important kind of quantum computer its power.[^v2-i14-magic] It is also the exact form of something Interlude 13 felt at Union South. A property isn't always sitting there waiting to be read. Sometimes the form you're handed helps make the answer.
<!-- End AI draft 2026-11-13. -->

### Decoherence: why the world looks classical

If the world is quantum, why don't we see cats in superposition, or tables in two places at once? The answer, developed by Dieter Zeh from 1970 and by Wojciech Zurek and others since, is **decoherence**, the same idea I used to take some of the mystery out of the double slit in that first talk.[^v2-i14-decoherence]

The key is entanglement with the environment. A quantum system is never truly alone: air molecules bounce off it, light scatters from it, it radiates heat. An interaction can entangle the system's state with the state of some piece of the environment, which carries away a record, however faint, of where the system was or what it was doing. Recall the double slit's interference term, $2\,\mathrm{Re}(\psi_L^{*}\psi_R)$. If a stray photon bounces off the electron near the slits, the photon's state becomes correlated with which slit the electron passed through, and the interference term gets multiplied by the overlap of the photon's two possible states. As those states become more distinguishable, their overlap shrinks; if they're perfectly distinguishable, it is zero, the interference term vanishes and the stripes disappear. Nothing has collapsed. The which-path information has simply leaked into the world, and without recovering or erasing that record, the electron alone can no longer show the interference. <!-- AI draft, 2026-11-22. -->In Chapter Δ's words, the environment is the system's milieu, and decoherence is the milieu taking a record; Chapter Δ's Alice called it exile, the alternatives' relations carried off into surroundings no one can gather back.<!-- End AI draft 2026-11-22. --> It is Chapter 1's rule caught in the act: only alternatives that nothing in the world can tell apart are allowed to interfere.

For anything large, that leakage is almost instantaneous. A dust grain in air is struck by so many molecules, and scatters so much light, that a superposition of it in two places a fraction of a millimeter apart would decohere in a time far shorter than any instrument could resolve. That's why the everyday world looks classical: not because quantum mechanics stops applying at some size, but because large things can't keep their possibilities to themselves. The boundary isn't size; it's isolation. Experimenters have demonstrated interference with ever larger objects by isolating them carefully: buckyball molecules of sixty carbon atoms in 1999, and, by 2019, molecules of about two thousand atoms.[^v2-i14-largemolecules]

### The measurement problem

Decoherence explains a great deal: why interference vanishes, why we never see superposed tables and why certain states, Zurek's pointer states from Interlude 13, are the ones that appear definite. But it doesn't explain everything, and the gap is where the first talk ran out of time, and the second talk began.

Schrödinger dramatized the gap in 1935 with his cat: sealed in a box with a radioactive atom, a detector and a vial of poison, so that if the atom decays, the cat dies.[^v2-i14-cat] After an hour, the atom is in a superposition of decayed and not decayed, and if the Schrödinger equation applies to everything, so are the detector, the vial and the cat. Decoherence tells us that the cat's two possibilities can no longer interfere with each other, and that the environment inside the box has recorded which happened. What it doesn't tell us is why, when we open the box, we find one cat, alive or dead, rather than the whole superposition carrying on, now including us.

That's the measurement problem in its sharpest form, and it comes in two stages. The first stage, why outcomes look classical and stop interfering, decoherence has largely solved. The second, why there's a single outcome at all, and what selects it with the probabilities the Born rule predicts, physics hasn't settled. The Schrödinger equation is smooth and deterministic; measurements are abrupt and random. Either something in nature interrupts the smooth evolution, or the smooth evolution never stops, and the single outcome we see is somehow a feature of where we stand within it. Choosing between those, and among the many variations on them, is what physicists mean by interpreting quantum mechanics. It's where my audience wanted to go from the start.


## The Second Talk: Meaning

Interpretations that retain standard quantum dynamics agree on its predictions: they use the same Schrödinger equation and Born rule. Physical-collapse theories, which we will meet below, change the dynamics and can be tested against them. What they disagree about is what the mathematics describes: what's actually there, and what happens when we look. The disagreement isn't idle. It's about whether the world splits, whether particles have positions, whether nature itself is random and whether the wave function is a thing, a tool or a state of knowledge. A survey of more than a thousand physicists, published in 2025, found no consensus at all, with the largest group favoring a version of the oldest view and many saying they weren't sure.[^v2-i14-survey]

### Copenhagen: the classical frame

The oldest view grew from the work of Bohr and Heisenberg in Copenhagen in the 1920s, and it isn't one doctrine so much as a family of attitudes. Its core is that quantum mechanics is a tool for predicting the results of measurements, and that measurements must be described in ordinary, classical language: the pointer on the dial points somewhere. The wave function isn't a picture of reality, but a way of calculating what the classical apparatus will register. Bohr's complementarity belongs here: wave and particle descriptions are both needed, never at once. The approach is pragmatic and enormously successful, and its critics say it doesn't answer the question so much as forbid it: where exactly does the quantum world end and the classical apparatus begin, and why? The physicist David Mermin once summarized the attitude of many of his colleagues as "Shut up and calculate."[^v2-i14-mermin]

### Many worlds: the equation never stops

In 1957, a graduate student at Princeton, Hugh Everett, proposed the most radical answer by taking the mathematics most literally. Suppose the Schrödinger equation never stops, and there's no collapse at all. Then when a measurement is made, the apparatus, and the observer, become entangled with the system, and the universe's state becomes a superposition of branches, in each of which the observer sees one outcome.[^v2-i14-everett] Schrödinger's cat is alive in one branch and dead in another, and the observer branches with it: there are two observers, each seeing one result, each unable to detect the other. Bryce DeWitt later popularized the idea as the "many worlds" interpretation.

Modern defenders, notably the philosopher of physics David Wallace, argue that decoherence is what makes the branches real and well defined: they're the stable, non-interfering structures that emerge from the single, evolving wave function, much as weather patterns emerge from air.[^v2-i14-wallace] The view is economical in its laws, since it needs nothing but the Schrödinger equation, and extravagant in what it implies, a vast and constantly splitting reality. Its hardest problem is probability: if every outcome happens, in what sense is one outcome "more likely" than another, as the Born rule says? David Deutsch and Wallace have argued that a rational agent who knows she'll branch should weight her expectations exactly by the Born rule. Whether that argument succeeds remains contested.

### Pilot waves: particles that have positions

In 1927, Louis de Broglie suggested, and in 1952 David Bohm developed, a completely different picture: particles always have definite positions, and they're guided by the wave function, which acts like a pilot wave, steering them along definite trajectories.[^v2-i14-bohm] In the double slit, each electron goes through one slit or the other, but its path is shaped by a wave that passes through both, which is why the dots form stripes. The theory is fully deterministic, and the apparent randomness reflects our ignorance of the particles' exact starting positions. It has hidden variables, in fact, and it survives Bell's theorem by being explicitly nonlocal: the motion of each particle depends instantly on the positions of others, however far away. Bell himself was among its admirers, because it showed so clearly what his theorem did and didn't rule out.

There's even a tabletop analogy. In 2005, Yves Couder and colleagues found that oil droplets bouncing on a vibrating bath of oil can "walk" across its surface, guided by the waves they themselves create, and reproduce surprising analogues of quantum behavior.[^v2-i14-droplets] The analogy has limits, since it can't reproduce entanglement, but it lets you watch a pilot wave at work in a dish.

### Collapse: nature interrupts itself

A third family of theories takes the abrupt collapse at face value and makes it physical. In 1986, Giancarlo Ghirardi, Alberto Rimini and Tullio Weber proposed that every particle's wave function spontaneously collapses, at random, very rarely: about once in a few hundred million years for a single particle.[^v2-i14-grw] An isolated electron would almost never collapse, so the quantum world would behave as usual. But a cat contains roughly 10²⁷ particles, all entangled, and if any one of them collapses, the whole superposition does; so a cat would settle into alive or dead within a tiny fraction of a second. Roger Penrose and Lajos Diósi have proposed a related idea in which gravity triggers the collapse. Unlike the other interpretations, collapse theories make different predictions from standard quantum mechanics, in principle: the random collapses would cause a faint, universal jiggling, producing tiny amounts of heat and radiation. Experiments deep underground have begun to test them, and in 2020 one, at the Gran Sasso laboratory in Italy, ruled out the simplest version of the gravity-triggered model.[^v2-i14-gransasso]

<!-- AI draft, 2026-11-13. -->
The same border is being approached from the other side. In 2023 a group in Zurich put a sapphire crystal of sixteen micrograms, some hundred thousand trillion atoms, into a superposition of two states of vibration.[^v2-i14-heavycat] And several teams are working toward an experiment proposed in 2017: place two small masses, each in a superposition of two positions, close enough to feel only each other's gravity, and see whether they become entangled. If they do, gravity has carried quantum information, and Interlude 12's stubborn macrostate theory has a quantum side after all.[^v2-i14-gravent]
<!-- End AI draft 2026-11-13. -->

### Knowledge and relations

Two more views, which Chapter 11 met, locate the strangeness not in the world but in the relationship between the world and those who describe it. QBism, developed by Christopher Fuchs, Rüdiger Schack and others, treats the wave function as an agent's personal degrees of belief about her future experiences, and collapse as nothing more mysterious than updating those beliefs. Carlo Rovelli's relational quantum mechanics holds that properties exist only relative to other systems, so that the cat is definitely alive or dead relative to the detector in the box, while still in superposition relative to the experimenter outside. Both dissolve the measurement problem by refusing a single, observer-free description of the world, which their critics consider too high a price.

<!-- AI draft, 2026-11-13. -->
Recent work has made this family of views harder to wave away. Eugene Wigner imagined a friend who measures a system inside a sealed laboratory while Wigner, outside, treats friend and system together as one large quantum state. For the friend, something definite has happened. For Wigner, it hasn't. In 2020 a team in Australia turned an extended version of that story into a theorem, with a small experiment to go with it. If quantum mechanics applies to observers, one of three comfortable assumptions has to go: that distant choices don't influence one another, that experimenters' choices are free, or that an observed event is a fact for everyone and not only for the one who saw it.[^v2-i14-friend] The third is exactly what Rovelli gives up, and what Chapter 1 gave up when it called a fact a mark with many witnesses.
<!-- End AI draft 2026-11-13. -->

### What is the wave function?

Behind all of these lies a question philosophers of physics have pursued in earnest: what kind of thing is the wave function? Is it **ontic**, a real physical thing or field, or **epistemic**, a description of our knowledge, like a probability distribution over facts we don't know? In 2012, Matthew Pusey, Jonathan Barrett and Terry Rudolph proved a theorem that sharply constrained the second option: under a reasonable assumption, that independently prepared systems have independent physical states, no model in which the wave function merely represents knowledge of an underlying reality can reproduce the predictions of quantum mechanics.[^v2-i14-pbr] If the assumption holds, the wave function corresponds to something real.

But real in what way? The wave function of a single particle can be pictured as a field in ordinary three-dimensional space. The wave function of two particles can't: it assigns an amplitude to every possible *pair* of positions, so it lives in a space of six dimensions, and the wave function of the universe's N particles lives in a space of 3N dimensions. The philosopher David Albert has argued that if we take quantum mechanics seriously, that vast space, configuration space, is where reality fundamentally lives, and the three-dimensional world we experience is, in some sense, an appearance arising within it.[^v2-i14-albert] Others, including Wallace, offer more conservative pictures in which the quantum state is a property of ordinary spacetime regions, nonlocal but not higher-dimensional. The debate is unresolved, and it's one of the most interesting in philosophy today, because it asks whether the world we see is the world at all.

<!-- AI draft, 2026-11-13. -->
### Why these rules and not others?

There's a newer way into the question, and it's the one I would add if I gave the second talk again. Instead of asking what the rules mean, ask why *these* rules. Could the world have run on some other calculus of possibility? Since about 2000, a small program has been rebuilding quantum theory from plain-language requirements, the way Einstein rebuilt the mechanics of motion from two postulates.

Within his five-axiom framework, Lucien Hardy showed in 2001 that quantum theory and ordinary probability part company at a single requirement: between any two definite states there must be a smooth, reversible route.[^v2-i14-hardy] A coin can only flip. A qubit can turn, through every angle between heads and tails, and turn back with nothing lost; that's the Bloch sphere, which the third talk will draw. A decade later, Giulio Chiribella, Giacomo Mauro D'Ariano and Paolo Perinotti rebuilt quantum theory in 2011 using five other informational requirements and a principle they call purification: whenever a part looks uncertain, the uncertainty can be read as that part's entanglement with something larger that is perfectly definite.[^v2-i14-purification] Ignorance about a piece is always compatible with complete knowledge of a whole.

Three more results show how tightly the rules are pinned. Why *squared* amplitudes? In 1981 William Wootters asked how many states lie between two given ones that an experimenter could actually tell apart. With the best measurement and a common sampling scale, the statistical distance becomes the angle between the two pure states in Hilbert space; square roots of probabilities supply the coordinates.[^v2-i14-wootters] The geometry of quantum states is the geometry of telling things apart. Why only *pairs*? The Born rule gives pairwise interference terms, with no irreducible three-way term; a three-slit experiment in 2010 looked for a three-way term and found none, to within about a percent.[^v2-i14-tripleslit] And why *complex* numbers? One can write a version of quantum theory with real numbers alone, and for decades the choice looked like a convenience. In 2021 a team showed that the real version makes different predictions for a network of entangled sources, and experiments the following year sided with the complex one.[^v2-i14-realqt] The square root of minus one isn't bookkeeping. It's in the world.

None of this says what the wave function is. But it changes the question. Within these frameworks, quantum theory can be recovered from a small set of requirements about what preparations, transformations and measurements are allowed. The requirements still need defending. If I gave that second talk again, I'd ask which experiment could make us surrender one of them. Reconstructing the house from its foundations is impressive; it doesn't tell us that no other foundations can bear a house.
<!-- End AI draft 2026-11-13. -->

### Two experiments from the second talk

I'd planned two experiments for the second talk, to show how strange the meaning becomes. The first was John Wheeler's **delayed choice**. In a two-path interferometer, you can choose, by inserting or removing a final beam splitter, whether to reveal the interference of the two paths (wavelike behavior) or which path the photon took (particlelike behavior). Wheeler pointed out in 1978 that you could make the choice *after* the photon has already passed the first splitter, so it seems as though the photon must "decide" retroactively whether it traveled as a wave or a particle.[^v2-i14-wheeler] In 2007, a team in France performed the experiment with single photons, switching the setting at random after the photon had entered the apparatus, and found exactly what quantum mechanics predicts.[^v2-i14-jacques] The lesson isn't that the future changes the past. It's that the photon never had a wave or particle story of its own; what it does is defined only by the whole arrangement, including the measurement at the end, complementarity, again, in the laboratory.

The second was the **quantum Zeno effect**, which brought the arrow of Chapter 12 into the quantum world. In 1977, Baidyanath Misra and George Sudarshan showed that in the ideal limit of arbitrarily frequent suitable measurements, you can prevent an unstable quantum system from changing at all: each measurement resets it, so a watched quantum pot never boils.[^v2-i14-zeno] In 1990, researchers at the National Institute of Standards and Technology demonstrated it with trapped ions, suppressing their transition between energy levels by observing them repeatedly.[^v2-i14-itano] Zeno's paradox of the frozen arrow, wrong about arrows, turns out to be right about atoms. It's hard to imagine a better image for the Still Arrow: a system held in place not by inertia, but by being looked at too often.


## The Third Talk: The Machines

The third talk was on my list but never given: the unusual things quantum mechanics lets us build. Some of them are so ordinary that we forget they're quantum at all.

Every transistor of Interlude 1 works because electrons in a crystal can occupy only certain bands of energy, separated by forbidden gaps, a consequence of electron waves in a periodic lattice; doping silicon shifts where electrons sit relative to those gaps, and the whole of digital electronics follows. Every laser works because photons are bosons, as Interlude 13 explained: an excited atom, struck by a photon of the right energy, emits a second photon identical to the first, and those identical photons pile up into a single, coherent beam. Superconductivity, the complete disappearance of electrical resistance in some materials at low temperatures, works because electrons pair up into what are called Cooper pairs, which behave like bosons and move through the crystal together, in one collective quantum state; it powers the magnets in MRI scanners and, as we'll see, many quantum computers.

Biology may exploit quantum effects in less obvious ways too, though here the evidence is thinner, and some early claims have been walked back. Enzymes appear to speed certain reactions by letting protons or electrons tunnel through energy barriers rather than climb over them. And some migrating birds may sense the Earth's magnetic field through pairs of electrons in a protein in their eyes, cryptochrome, whose quantum spin states are sensitive to magnetic direction.[^v2-i14-birds] Claims that photosynthesis relies on long-lived quantum coherence have been debated and largely scaled back.[^v2-i14-photosynthesis] Quantum biology is a real field, but a young one, and its strongest results are narrower than its headlines.

The machine that makes quantum mechanics itself the engine, though, is the quantum computer.

### The qubit

A classical bit is either 0 or 1. A quantum bit, a **qubit**, can be in any superposition of the two:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \qquad |\alpha|^2 + |\beta|^2 = 1$$

which is the state the reader met in the first talk. Because α and β are complex numbers, a qubit's pure states, with an overall phase ignored, form the surface of a sphere, the Bloch sphere: |0⟩ at the north pole, |1⟩ at the south pole, and every superposition somewhere in between, with latitude setting the probabilities and longitude the phase. Measure the qubit, and the Born rule turns it into an ordinary 0 or 1, at random, with those probabilities.

<!-- DIAGRAM (greyscale): The Bloch sphere. North pole labeled |0⟩, south pole |1⟩; points on the equator labeled (|0⟩ + |1⟩)/√2 and (|0⟩ − |1⟩)/√2 and (|0⟩ ± i|1⟩)/√2; a state vector at an arbitrary point, with its polar angle (setting the probabilities) and azimuthal angle (the phase) marked. -->

![The Bloch sphere maps a pure qubit to a direction, with polar angle controlling measurement probabilities and azimuth controlling relative phase.](assets/14-interlude/bloch-sphere.svg)

*Figure I14.3 — One qubit, two angles. Pure states lie on the surface; mixed states fill the interior. Opposite points are orthogonal states. The overall phase is absent because it changes no measurement probability.*

The power comes with more than one qubit. Two qubits have four basis states (|00⟩, |01⟩, |10⟩, |11⟩), and a general state is a superposition of all four, with four complex amplitudes; *n* qubits have 2ⁿ amplitudes. Three hundred qubits, in principle, carry more amplitudes than there are atoms in the observable universe. That's often summarized as "a quantum computer tries every answer at once," which is wrong in a way worth understanding. A measurement returns just one outcome, at random. If the computer merely held every answer in superposition, reading it out would give you a random one, which is no better than guessing.

<!-- AI draft, 2026-11-13. -->
### What a qubit holds, and what it won't give up

Chapter 11 measured information in bits and promised that the quantum kind would behave differently. It does, in two ways that pull against each other. A qubit's state takes two complex numbers to write down, and *n* qubits take 2ⁿ, so in that sense a few hundred qubits hold more than the universe could store on paper. But try to read it out, and a theorem of Alexander Holevo's from 1973 applies: without pre-shared entanglement, a message encoded in *n* qubits can convey no more than *n* ordinary bits of information to its reader.[^v2-i14-holevo] The rest is real, and it does work during a computation, and it can't be looked at.

Nor can it be copied. In 1982 William Wootters and Wojciech Zurek, and independently Dennis Dieks, proved that no machine can take an unknown quantum state and produce two of it; the mathematics of superposition forbids it in three lines.[^v2-i14-nocloning] (What you can do is *move* it. Quantum teleportation transfers a state from one particle to another by using up a shared entangled pair and sending two ordinary bits, and it destroys the original as it goes.) Chapter 11 said a fact is a piece of information the world has copied widely enough for anyone to read off. Here is the other half of that sentence. An arbitrary unknown quantum state can't be copied, so its full state can't become a fact by being broadcast. Only what survives being broadcast into the surroundings, the classical residue, gets to be common knowledge. The next interlude is about that residue.
<!-- End AI draft 2026-11-13. -->

### Interference is the engine

What a quantum computer actually does is choreograph interference. It applies a sequence of operations, called **gates**, each a precise rotation of the qubits' states. A few are enough to do anything. The **Hadamard gate** turns |0⟩ into the equal superposition (|0⟩ + |1⟩)/√2, opening up possibilities. **Phase gates** shift the phase of one part of a superposition relative to another, without changing the probabilities in the 0/1 basis. And the **CNOT gate** flips a second qubit if and only if a first is 1, which is how entanglement is made: a Hadamard on one qubit followed by a CNOT produces the Bell state of the first talk.

A quantum algorithm is a choreography in which the amplitudes of wrong answers, arriving by many different paths, cancel each other out, as the dark stripes do in the double slit, while the amplitudes of right answers reinforce, so that when the qubits are finally measured, a right answer is very likely to appear. The art is finding problems with enough hidden structure for such a choreography to exist. For most problems, none is known.

### What quantum computers can do

A handful of algorithms show where the advantage lies. In 1994, Peter Shor found a quantum algorithm that factors large numbers in polynomial time, far faster than any known classical method for general integers, by finding the period of a mathematical function through interference.[^v2-i14-shor] That's a threat to much of the cryptography that protects the internet, whose public-key schemes rely on factoring or related problems such as discrete logarithms being hard, and it's why, in 2024, the U.S. National Institute of Standards and Technology published the first standards for "post-quantum" cryptography designed to resist quantum attack, a subject Interlude 17 will take up.[^v2-i14-pqc] In 1996, Lov Grover found an algorithm that searches an unstructured list of N items in about √N steps rather than N, a real but modest speedup. And the use Richard Feynman proposed in 1981, when he first suggested building quantum computers, may matter most: simulating quantum systems themselves, such as molecules and materials, which classical computers find exponentially hard, because nature, as Feynman put it, isn't classical.[^v2-i14-feynman] Designing catalysts, batteries and drugs from quantum simulation is the application many researchers expect first.

### What they can't do

Quantum computers aren't faster at everything. Most computer scientists believe they can't efficiently solve the hardest class of search and optimization problems, the NP-complete problems, and for many everyday tasks they offer no advantage at all. Loading large amounts of classical data into qubits is itself slow, which limits their use for big-data problems. They'll be specialized accelerators alongside classical computers, as graphics chips are, not replacements for them.

### Building one

The obstacle is decoherence, the first talk's villain. A qubit's delicate superposition leaks into its environment within microseconds to seconds, depending on the hardware, and every gate adds a little error. The answer is **quantum error correction**, which Shor also pioneered: spreading the information of one "logical" qubit across many physical qubits, so that errors can be detected and fixed without measuring, and so destroying, the information itself.[^v2-i14-qec] Below a threshold, and with the noise and control conditions of fault tolerance satisfied, larger codes can drive the logical error rate down exponentially in their code distance. In December 2024, Google reported a superconducting chip, Willow, on which successively larger surface codes gave sustained below-threshold error suppression.[^v2-i14-willow] The target is moving too: a 2025 estimate from the same company put the job of factoring a 2048-bit RSA key at under a million noisy qubits running for less than a week, some twenty times fewer qubits than had been thought a few years earlier.[^v2-i14-rsa]

The hardware is still a race among very different physical systems. Google's and IBM's qubits are superconducting circuits cooled to a hundredth of a degree above absolute zero. Others use trapped ions held in electric fields, neutral atoms arranged by laser "tweezers," photons, or the spins of single electrons in silicon. Microsoft is pursuing "topological" qubits, which would store information in a way protected by the shape of a quantum state, though its 2025 claims of progress have been disputed.[^v2-i14-majorana] Claims of "quantum advantage," a quantum computer beating any classical one at some task, have been made since 2019, and several were later matched by cleverer classical methods; broadly useful, fault-tolerant advantage remains the larger goal. A practical, error-corrected quantum computer able to break today's encryption is widely expected to take years more, perhaps a decade or longer; estimates vary and keep shifting.

For my third talk, then, the useful question would be how much reliable computation reaches the answer. A qubit count leaves out the length of the calculation, the errors accumulated along it, and the repetitions needed to obtain a useful result. The classical competitor belongs in the comparison too. A machine can win the demonstration while the problem we wanted solved is still waiting outside.

## Bob, Through the Looking-Glass: Possibility, Probability and Hilbert Space

<!-- Sam's Bob: first paragraph, conjecture and closing paragraph are the author's; the middle is an AI draft, revised 2026-11-13. Established results that stood here have moved into "Why these rules and not others?"; the previous version is kept in 01-chapter-relocations.md. -->
*The conjecture, in one line: possibility is unweighted, probability is weighted, and a quantum amplitude is a possibility that carries a phase, which is what lets possibilities cancel before anything becomes probable.*


This book began, in Chapter 1, on a floor of possibility. Quantum mechanics is the place where physics comes closest to describing that floor directly, and I think the words we use for it are worth separating. A **possibility** is unweighted: something that could be, or could happen, with no measure of how likely. A **probability** is a possibility with a weight: a number between zero and one, and a collection of probabilities must add up to one. And a quantum **amplitude** is something in between and stranger than both: a possibility that carries not only a size but a phase. The phase is what lets amplitudes do what probabilities never can, which is cancel. Two possibilities, each with some chance of happening, can combine to give no chance at all, as the dark stripes in the double slit show.

So here's my conjecture: that Hilbert space is the geometry of possibility before it becomes probability. Possibilities, on this view, aren't points or tallies, but shapes, wavelike, with phase, and when they're combined, they interfere. Probability is what's left when a shape meets a measurement, when the possibilities are bounded by what the world registers. Several pieces of established physics support the picture. Gleason's theorem, from the first talk, shows that once possibilities have the geometry of a Hilbert space, the Born rule is essentially the only consistent way to turn them into probabilities. Quantization is what possibility looks like when it's bounded, as the guitar string showed. And the path sum says the laws of motion are the histories that survive their own interference.

The second talk ended with a list of results about why the rules are what they are. Down here I can say what I think each one is telling us, if possibility is the floor. This is my second swing at the question Chapter 1 left open: why possibilities should come as waves at all.

*Hardy: phase is the price of moving next door.* <!-- AI draft, 2026-11-22. -->Interlude 12's Bob added a rule, as a hypothesis rather than a derivation: that the world steps to the possibility next door, and that a tick is one such step. Grant it for a moment. A move made inside everything-there-is has no outside to lose anything to.<!-- End AI draft 2026-11-22. --> Hardy's result gives me a direction, not the derivation: can those lossless neighboring moves earn his other axioms too? If they can, phase needn't be an extra ingredient. It could be what a possibility has to carry to change smoothly into its neighbor and be able to come back.

*Wootters: Hilbert space is a map of possibility space.* If the angle between two states counts the distinguishable possibilities lying between them, then Hilbert space is possibility space with its distances marked, in units of Chapter 11's closed doors. Amplitudes are square roots of probabilities for a reason a carpenter would recognize: they are the coordinates in which those distances add by Pythagoras.

*Interlude 12: a wave is a possibility keeping time.* <!-- AI draft, 2026-11-22. -->That interlude said a state of definite energy does nothing but turn its phase, a turning no one can see on its own, and its Bob guessed that a tick is a step to the possibility next door. Put the two together with care. A single dial, alone, shows nothing; a stationary state takes no steps at all. But in the path sum, each history carries its own angle, its action counted in units of ħ, which on my reading is its count of steps. Two histories that end in the same place, and that nothing in the world can tell apart, can only be compared dial against dial, and the comparison is what shows.<!-- End AI draft 2026-11-22. --> Where the dials agree, they add. Where they're opposite, they cancel. On this reading possibilities come as waves because each one keeps time, and time kept on a dial is a wave. The complex numbers that the 2022 experiments insisted on are the dial.

*Purification: a particle is a piece peeled from the whole.* A lone particle is a modeling convenience, a holon described as if it had no milieu, a piece peeled away from the mutual, wholesale entanglement we call the universe, and quantum strangeness is what the piece looks like while it's peeled. Decoherence, in the first talk, was the piece rejoining the consensus.

The path sum also hands me an equation for something Chapter 1 could only assert: that the likeliest path is the cheapest. Physicists have a legal trick with a long record: where the rotation onto imaginary time admits a positive measure, each path's spinning arrow turns into a plain weight.[^v2-i14-euclidean]

$$p[\text{path}] \propto e^{-S_E/\hbar}, \quad\text{which is to say}\quad S_E = -\hbar \ln p + \text{const.}$$

Set that beside the relation from Chapter 1's rabbit hole, the one Boltzmann's statistics gives for states in a warm bath:

$$E_i - E_j = -k_B T \ln\frac{p_i}{p_j}$$

Action is to histories what energy is to states: the logarithm of a likelihood, wearing units. Planck's constant plays the role that thermal energy, $k_B T$, played, as the exchange rate between cost and likelihood. In that rotated picture, quantum fluctuation and thermal jiggling are the same mathematics. I can't claim the rotation is more than a calculating device. But if energy is a gradient in possibility, as Chapter 1 wagered, then action is the same gradient for whole histories, and ħ is the price of a nat of story, or ħ ln 2 for a bit.

And there's a bill I haven't paid. Chapter 1 weighted whole worlds by the length of their recipes, following Russell Standish: the simpler the world, the more of possibility it turns up in. Quantum mechanics weights the branches *inside* a world by squared amplitude, and Gleason says nothing else is consistent. Those are two censuses. If they are one, then the many worlds of the second talk cost nothing extra: the branches are just the possibilities next door, already on the menu, and Everett's extravagance was only possibility doing its sums. If they aren't one, my free lunch comes with a second check. Standish and, more recently, Markus Müller have tried to derive quantum-like rules from the counting of observers' possible states; neither claims to have finished.[^v2-i14-twocensuses]

What's established: amplitudes and their interference, Gleason's theorem, the path sum and its classical limit, its formal twinship with statistical mechanics, the need for complex numbers, and the reconstructions of Hardy, Chiribella and Wootters, each a theorem within its own assumptions. What's conjecture: that Hilbert space is the geometry of possibility; that adjacency without loss, granted Interlude 12's stepping rule, is why possibilities have phase; that phase is a count of ticks; and that the two censuses are one. What might test it: a derivation of the Born weights from recipe counting would settle the last, and a failure of quantum mechanics at large scales, of the kind collapse theories predict and experiments keep pushing against, would embarrass all four.

That brings me back to the lesson of my two talks. My audience pulled me from mechanism toward meaning, and from meaning back toward mechanism, and neither alone satisfied them. Perhaps that's not only a lesson about teaching. In quantum mechanics, the mathematics has proved more reliable than any picture of what it describes; the formalism has, in a sense, become its own interpretation. And the philosophers, arguing about wave functions and branches, may be reaching for the mechanism the mathematics hasn't yet revealed. If so, mechanism and meaning aren't two halves of one subject, to be taught in two talks. They're two views of one thing, the way a particle and a wave are, and the thing itself, like the quantum field beneath them both, is neither.

![](../assets/shared/separator.png)

> ***Mneme:** I remember arrowheads under the soil, and stories built on top of them as if the ground were empty.*
>
> ***Logos:** Physics once believed the hidden was only detail too small to see. Then it learned the hidden can be neither local nor settled.*
>
> ***Mneme:** So what's buried can still move what stands above it.*
>
> ***Logos:** From a distance, and without asking the surface for permission.*
>
> ***Both:** What we don't measure isn't absent. It's waiting to interfere.*


<!-- SOURCE NOTES: verify each before print. -->

[^v2-i14-born]: Max Born, ["Zur Quantenmechanik der Stoßvorgänge"](https://doi.org/10.1007/bf01397477) (1926), *Zeitschrift für Physik* 37: 863–867; Nobel Prize in Physics 1954.

[^v2-i14-gleason]: Andrew M. Gleason, ["Measures on the Closed Subspaces of a Hilbert Space"](https://doi.org/10.1512/iumj.1957.6.56050) (1957), *Journal of Mathematics and Mechanics* 6: 885–893. The theorem assumes additive, normalized, noncontextual probabilities on the projectors of a real or complex Hilbert space of dimension at least three. It does not derive that space from possibility alone. Mixed states require density operators; generalized measurements need a broader account than the projective examples used here.

[^v2-i14-epr]: A. Einstein, B. Podolsky and N. Rosen, ["Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?"](https://doi.org/10.1103/physrev.47.777) (1935), *Physical Review* 47: 777–780.

[^v2-i14-chsh]: John F. Clauser, Michael A. Horne, Abner Shimony and Richard A. Holt, ["Proposed Experiment to Test Local Hidden-Variable Theories"](https://doi.org/10.1103/physrevlett.23.880) (1969), *Physical Review Letters* 23: 880–884.

[^v2-i14-tsirelson]: The quantum maximum, 2√2, is known as Tsirelson's bound: B. S. Cirel'son, ["Quantum generalizations of Bell's inequality"](https://doi.org/10.1007/bf00417500) (1980), *Letters in Mathematical Physics* 4: 93–100.

[^v2-i14-loopholefree]: B. Hensen et al., ["Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres"](https://doi.org/10.1038/nature15759) (2015), *Nature* 526: 682–686; [Marissa Giustina et al. (2015)](https://doi.org/10.1103/PhysRevLett.115.250401) and [Lynden K. Shalm et al. (2015)](https://doi.org/10.1103/PhysRevLett.115.250402), *Physical Review Letters* 115: 250401 and 250402. Nobel Prize in Physics 2022 (Alain Aspect, John F. Clauser and Anton Zeilinger). Figure I14.2 uses Hensen’s reported S = 2.42 ± 0.20, with the published conventional uncertainty, rather than invented results near the quantum maximum. The paper’s memory-aware local-realist test gave p ≤ 0.039; that test is distinct from reading a Gaussian error bar.

[^v2-i14-nosignal]: For a bipartite state, a local trace-preserving operation on one side leaves the other side’s reduced state unchanged. Conditioning on selected outcomes requires communicating which outcomes were selected. This is why entanglement correlations do not provide a controllable faster-than-light signal.

[^v2-i14-decoherence]: H. Dieter Zeh, ["On the interpretation of measurement in quantum theory"](https://doi.org/10.1007/BF00708656) (1970), *Foundations of Physics* 1: 69–76; Wojciech H. Zurek, ["Decoherence and the Transition from Quantum to Classical"](https://doi.org/10.1063/1.881293) (1991), *Physics Today* 44(10): 36–44. Partial environmental distinguishability reduces visibility continuously. In an isolated ideal experiment, access to the joint state can restore interference; practical macroscopic irreversibility is not a fundamental collapse. “Exile” is the book’s interpretation of this dispersal.

[^v2-i14-largemolecules]: Markus Arndt et al., ["Wave–particle duality of C60 molecules"](https://doi.org/10.1038/44348) (1999), *Nature* 401: 680–682; Yaakov Y. Fein et al., ["Quantum superposition of molecules beyond 25 kDa"](https://doi.org/10.1038/s41567-019-0663-9) (2019), *Nature Physics* 15: 1242–1245.

[^v2-i14-cat]: Erwin Schrödinger, ["Die gegenwärtige Situation in der Quantenmechanik"](https://doi.org/10.1007/bf01491891) (1935), *Naturwissenschaften* 23: 807–812.

[^v2-i14-survey]: Elizabeth Gibney, [“Physicists disagree wildly on what quantum mechanics says about reality, Nature survey shows”](https://www.nature.com/articles/d41586-025-02342-y) (2025), *Nature* 643: 1175–1179. The survey had 1,101 usable responses, about 7% of those invited; it reports this responding sample, not a census of all physicists.

[^v2-i14-mermin]: N. David Mermin, ["What's Wrong with this Pillow?"](https://doi.org/10.1063/1.2810963) (1989), *Physics Today* 42(4): 9; Mermin has said he coined the phrase, which is often misattributed to Feynman.

[^v2-i14-everett]: Hugh Everett III, ["'Relative State' Formulation of Quantum Mechanics"](https://doi.org/10.1103/revmodphys.29.454) (1957), *Reviews of Modern Physics* 29: 454–462.

[^v2-i14-wallace]: David Wallace, [*The Emergent Multiverse: Quantum Theory according to the Everett Interpretation*](https://academic.oup.com/book/25622) (2012), especially its emergence and probability arguments. The decision-theoretic Born-rule argument is an argument within Everettian assumptions, not an interpretation-independent experimental selection.

[^v2-i14-bohm]: David Bohm, ["A Suggested Interpretation of the Quantum Theory in Terms of 'Hidden' Variables. I"](https://doi.org/10.1103/PhysRev.85.166) and [II](https://doi.org/10.1103/PhysRev.85.180) (1952), *Physical Review* 85: 166–193.

[^v2-i14-droplets]: Yves Couder and Emmanuel Fort, ["Single-Particle Diffraction and Interference at a Macroscopic Scale"](https://doi.org/10.1103/physrevlett.97.154101) (2006), *Physical Review Letters* 97: 154101; see also John W. M. Bush, "Pilot-Wave Hydrodynamics" (2015), *Annual Review of Fluid Mechanics* 47: 269–292. The first walking-droplet report is Y. Couder, S. Protière, E. Fort and A. Boudaoud, [“Walking and orbiting droplets”](https://doi.org/10.1038/437208a) (2005), *Nature* 437: 208. The diffraction/interference paper followed in 2006. The driven fluid apparatus is an analogy, not a local model reproducing Bell violations.

[^v2-i14-grw]: G. C. Ghirardi, A. Rimini and T. Weber, ["Unified dynamics for microscopic and macroscopic systems"](https://doi.org/10.1103/physrevd.34.470) (1986), *Physical Review D* 34: 470–491. The original example rate, 10⁻¹⁶ s⁻¹ per constituent, corresponds to about 317 million years. Amplification concerns a superposition whose differing mass configurations are correlated across many constituents; no claim is made that every particle in a real cat is mutually entangled in every degree of freedom.

[^v2-i14-gransasso]: Sandro Donadi et al., ["Underground test of gravity-related wave function collapse"](https://doi.org/10.1038/s41567-020-1008-4) (2021), *Nature Physics* 17: 74–78. Published online in September 2020, with the 2021 volume date. The excluded case is the natural, parameter-free Diósi–Penrose model tested in that paper, not all gravitational-collapse proposals.

[^v2-i14-pbr]: Matthew F. Pusey, Jonathan Barrett and Terry Rudolph, ["On the reality of the quantum state"](https://doi.org/10.1038/nphys2309) (2012), *Nature Physics* 8: 475–478. The result excludes overlap between the underlying-state distributions of distinct pure quantum states under preparation independence. It does not identify the wave function with a literal field in ordinary space, nor select an interpretation.

[^v2-i14-albert]: David Z. Albert, "Elementary Quantum Metaphysics" (1996), in J. T. Cushing et al. (eds.), *Bohmian Mechanics and Quantum Theory*; Alyssa Ney and David Z. Albert (eds.), *The Wave Function* (2013).

[^v2-i14-wheeler]: John Archibald Wheeler, [“The ‘Past’ and the ‘Delayed-Choice’ Double-Slit Experiment”](https://www.sciencedirect.com/science/article/pii/B9780124732506500066) (1978), in A. R. Marlow (ed.), *Mathematical Foundations of Quantum Theory*, pp. 9–48. The later experiment below tests the predicted dependence on the final arrangement, not a controllable rewriting of the past.

[^v2-i14-jacques]: Vincent Jacques et al., ["Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment"](https://doi.org/10.1126/science.1136303) (2007), *Science* 315: 966–968.

[^v2-i14-zeno]: B. Misra and E. C. G. Sudarshan, ["The Zeno's paradox in quantum theory"](https://doi.org/10.1063/1.523304) (1977), *Journal of Mathematical Physics* 18: 756–763. Exact freezing is an ideal limit. Finite measurement sequences suppress the appropriate transitions; changing measurement intervals or the spectral environment can instead enhance decay. The Still Arrow comparison is an analogy.

[^v2-i14-itano]: Wayne M. Itano et al., ["Quantum Zeno effect"](https://doi.org/10.1103/physreva.41.2295) (1990), *Physical Review A* 41: 2295–2300.

[^v2-i14-birds]: P. J. Hore and Henrik Mouritsen, ["The Radical-Pair Mechanism of Magnetoreception"](https://doi.org/10.1146/annurev-biophys-032116-094545) (2016), *Annual Review of Biophysics* 45: 299–344; the hypothesis remains under active investigation.

[^v2-i14-photosynthesis]: For a critical review, see Hong-Guang Duan et al., ["Nature does not rely on long-lived electronic quantum coherence for photosynthetic energy transfer"](https://doi.org/10.1073/pnas.1702261114) (2017), *PNAS* 114: 8493–8498.

[^v2-i14-shor]: Peter W. Shor, ["Algorithms for quantum computation: discrete logarithms and factoring"](https://doi.org/10.1109/sfcs.1994.365700) (1994), Proceedings of the 35th Annual Symposium on Foundations of Computer Science; Lov K. Grover, ["A fast quantum mechanical algorithm for database search"](https://doi.org/10.1145/237814.237866) (1996), STOC. Shor also solves discrete logarithms, threatening elliptic-curve schemes as well as RSA. The best known classical general factoring algorithms are subexponential, not polynomial. Grover’s square-root result counts oracle queries; constructing or loading the oracle can dominate the cost.

[^v2-i14-pqc]: NIST, [approval of FIPS 203, 204 and 205](https://www.nist.gov/news-events/news/2024/08/announcing-approval-three-federal-information-processing-standards-fips), 13 August 2024: ML-KEM key establishment, ML-DSA signatures and SLH-DSA signatures. Interlude 17 owns the fuller security discussion.

[^v2-i14-feynman]: Richard P. Feynman, ["Simulating Physics with Computers"](https://doi.org/10.1007/bf02650179) (1982), *International Journal of Theoretical Physics* 21: 467–488, from a 1981 lecture.

[^v2-i14-qec]: Peter W. Shor, ["Scheme for reducing decoherence in quantum computer memory"](https://doi.org/10.1103/physreva.52.r2493) (1995), *Physical Review A* 52: R2493–R2496. Threshold claims require suitable error rates, locality/correlation bounds and reliable control and decoding. In a surface code, error suppression is exponential in code distance, while the number of physical qubits grows roughly as its square. Error syndromes reveal faults without reading the protected logical amplitudes.

[^v2-i14-willow]: Google Quantum AI, ["Quantum error correction below the surface code threshold"](https://doi.org/10.1038/s41586-024-08449-y) (2025), *Nature* 638: 920–926, announced December 2024. The earlier [2023 surface-code scaling experiment](https://doi.org/10.1038/s41586-022-05434-1) already showed a modest improvement from distance three to five. Willow demonstrated sustained suppression across increasing distances, with a reported factor 2.14 ± 0.02 per distance increase of two.

[^v2-i14-majorana]: Microsoft Azure Quantum et al., [“Interferometric single-shot parity measurement in InAs–Al hybrid devices”](https://doi.org/10.1038/s41586-024-08445-2) (2025), *Nature* 638: 651–655, and its peer-review file. The measured parity readout is narrower than establishing protected topological qubits; the Nature editors explicitly distinguish the paper’s evidence from the public Majorana claim. This account retains Volume II’s pre-March-2026 horizon.

<!-- NEW SOURCE NOTES, AI draft 2026-11-12; given from memory, to be verified. -->

[^v2-i14-pathintegral]: R. P. Feynman, ["Space-Time Approach to Non-Relativistic Quantum Mechanics"](https://doi.org/10.1103/revmodphys.20.367) (1948), *Reviews of Modern Physics* 20: 367–387; Richard P. Feynman, *QED: The Strange Theory of Light and Matter* (1985), for the arrows. The "totalitarian principle" is commonly attributed to Gell-Mann and echoes a line of T. H. White. The classical path makes the action stationary, which is not always a minimum. The displayed sum is schematic: the continuum expression requires a measure, normalization and limiting prescription. The equal-arrow picture is appropriate to the simple real-action path-integral example, not a universal finite counting rule. The relevant classical-limit quantity is the variation of action in units of ħ; several stationary histories can contribute.

[^v2-i14-euclidean]: A. Zee, *Quantum Field Theory in a Nutshell*, 2nd ed. (2010), on Euclidean path integrals. The positive-weight reading applies only when analytic continuation and a positive measure are available; sign problems and complex actions obstruct it. Here p is a normalized weight or density relative to that measure, not a real-time path probability. S_E/ħ resembles E/(k_B T), but ħ is not a physical temperature: thermal quantum calculations have imaginary-time extent ħ/(k_B T). Natural logarithms count nats; one bit gives ħ ln 2. Bob’s cost/gradient interpretation remains an additional conjecture.

[^v2-i14-hardy]: Lucien Hardy, [“Quantum Theory From Five Reasonable Axioms”](https://arxiv.org/abs/quant-ph/0101012) (2001). Continuity of reversible transformations is one of five axioms; dropping continuity yields classical probability within that framework. Neither neighboring steps nor absence of an outside implies those axioms or reversibility by itself. That additional bridge is Bob’s wager.

[^v2-i14-purification]: Giulio Chiribella, Giacomo Mauro D'Ariano and Paolo Perinotti, ["Informational derivation of quantum theory"](https://doi.org/10.1103/physreva.84.012311) (2011), *Physical Review A* 84: 012311. [Author’s preprint](https://arxiv.org/abs/1011.6451). Purification singles out quantum theory within the class defined by five other postulates; it is not sufficient on its own. A pure whole can have mixed parts without being a collection of definite local properties.

[^v2-i14-twocensuses]: Russell K. Standish, ["Why Occam's Razor"](https://doi.org/10.1023/B:FOPL.0000032475.18334.0e) (2004), *Foundations of Physics Letters* 17: 255–266, and *Theory of Nothing* (2006); Markus P. Müller, ["Law without law: from observer states to physics via algorithmic information theory"](https://doi.org/10.22331/q-2020-07-20-301) (2020), *Quantum* 4: 301. Both are research proposals, not established derivations of the Born rule. [Standish’s preprint](https://arxiv.org/abs/physics/0001020) and [Müller’s paper](https://quantum-journal.org/papers/q-2020-07-20-301/) are distinct frameworks. Positive recipe weights do not automatically yield destructive interference or a Born measure. A derivation would need an explicit common sample space, measure and composition rule; “collapse would embarrass all four” is a research warning, not four already specified falsification tests.

<!-- NEW SOURCE NOTES, AI draft 2026-11-13; given from memory, to be verified. -->

[^v2-i14-reichenbach]: Hans Reichenbach, *The Direction of Time* (1956), §19, for the principle of the common cause.

[^v2-i14-finetuning]: Christopher J. Wood and Robert W. Spekkens, ["The lesson of causal discovery algorithms for quantum correlations: causal explanations of Bell-inequality violations require fine-tuning"](https://doi.org/10.1088/1367-2630/17/3/033002) (2015), *New Journal of Physics* 17: 033002.

[^v2-i14-cosmicbell]: Dominik Rauch et al., ["Cosmic Bell Test Using Random Measurement Settings from High-Redshift Quasars"](https://doi.org/10.1103/physrevlett.121.080403) (2018), *Physical Review Letters* 121: 080403; The BIG Bell Test Collaboration, ["Challenging local realism with human choices"](https://doi.org/10.1038/s41586-018-0085-3) (2018), *Nature* 557: 212–216. Such experiments constrain, and cannot exclude, "superdeterministic" models in which settings and hidden variables are correlated from the outset.

[^v2-i14-ks]: Simon Kochen and E. P. Specker, ["The Problem of Hidden Variables in Quantum Mechanics"](https://doi.org/10.1512/iumj.1968.17.17004) (1967), *Journal of Mathematics and Mechanics* 17: 59–87; J. S. Bell, ["On the Problem of Hidden Variables in Quantum Mechanics"](https://doi.org/10.1103/revmodphys.38.447) (1966), *Reviews of Modern Physics* 38: 447–452. The theorem applies to systems with three or more distinguishable states.

[^v2-i14-magic]: Mark Howard, Joel Wallman, Victor Veitch and Joseph Emerson, ["Contextuality supplies the 'magic' for quantum computation"](https://doi.org/10.1038/nature13460) (2014), *Nature* 510: 351–355. The result concerns one model of fault-tolerant computation (magic-state distillation with qudits of odd prime dimension).

[^v2-i14-heavycat]: Marius Bild et al., ["Schrödinger cat states of a 16-microgram mechanical oscillator"](https://doi.org/10.1126/science.adf7553) (2023), *Science* 380: 274–278. The superposed states differ by a displacement far smaller than an atom.

[^v2-i14-gravent]: Sougato Bose et al., ["Spin Entanglement Witness for Quantum Gravity"](https://doi.org/10.1103/physrevlett.119.240401) (2017), *Physical Review Letters* 119: 240401; C. Marletto and V. Vedral, ["Gravitationally Induced Entanglement between Two Massive Particles is Sufficient Evidence of Quantum Effects in Gravity"](https://doi.org/10.1103/physrevlett.119.240402) (2017), *Physical Review Letters* 119: 240402. The experiment has not yet been performed, and what exactly a positive result would establish is debated. The entanglement inference assumes that gravity is the local mediator and that other entangling interactions have been excluded. It would constrain classical mediator descriptions under those assumptions; it would not by itself identify a complete quantum theory of spacetime.

[^v2-i14-friend]: Kok-Wei Bong et al., ["A strong no-go theorem on the Wigner's friend paradox"](https://doi.org/10.1038/s41567-020-0990-x) (2020), *Nature Physics* 16: 1199–1205; see also Daniela Frauchiger and Renato Renner, "Quantum theory cannot consistently describe the use of itself" (2018), *Nature Communications* 9: 3711. The experiment used a photon's path as a stand-in for the "friend"; whether such a system counts as an observer is part of what is at issue. The theorem assumes quantum evolution controllable at the scale assigned to the observer. It constrains a conjunction of assumptions; it does not experimentally select relational quantum mechanics or establish the book’s ontology of witnessed facts.

[^v2-i14-wootters]: W. K. Wootters, ["Statistical distance and Hilbert space"](https://doi.org/10.1103/physrevd.23.357) (1981), *Physical Review D* 23: 357–362. Statistical distance optimizes distinguishability over measurements and uses a sampling convention. For pure states the resulting angle is arccos|⟨ψ|φ⟩|. This is not a literal finite tally of all intervening possibilities, and the result alone does not derive complex phases from positive probabilities.

[^v2-i14-tripleslit]: Urbasi Sinha et al., ["Ruling Out Multi-Order Interference in Quantum Mechanics"](https://doi.org/10.1126/science.1190545) (2010), *Science* 329: 418–421, following a proposal by Rafael Sorkin.

[^v2-i14-realqt]: Marc-Olivier Renou et al., ["Quantum theory based on real numbers can be experimentally falsified"](https://doi.org/10.1038/s41586-021-04160-4) (2021), *Nature* 600: 625–629; [Ming-Cheng Chen et al. (2022)](https://doi.org/10.1103/PhysRevLett.128.040403), *Physical Review Letters* 128: 040403; [Zheng-Da Li et al. (2022)](https://doi.org/10.1103/PhysRevLett.128.040402), *Physical Review Letters* 128: 040402. The result assumes that independent sources are described by independent states. The tests retain the usual tensor-product composition and independent-source assumptions. A real-number reformulation with extra shared structure falls outside that comparison. “It’s in the world” is the author’s reading of the operational constraint, not a claim that every mathematically equivalent real encoding is impossible.

[^v2-i14-holevo]: A. S. Holevo, [“Bounds for the quantity of information transmitted by a quantum communication channel”](https://www.mathnet.ru/eng/ppi903) (1973), *Problems of Information Transmission* 9: 177–183. The bound concerns accessible classical information in the transmitted quantum system without prior shared entanglement. Dense coding can transmit two classical bits per sent qubit by consuming shared entanglement. Arbitrarily precise amplitude parameters are not an accessible store of that many classical bits.

[^v2-i14-nocloning]: W. K. Wootters and W. H. Zurek, ["A single quantum cannot be cloned"](https://doi.org/10.1038/299802a0) (1982), *Nature* 299: 802–803; D. Dieks, ["Communication by EPR devices"](https://doi.org/10.1016/0375-9601(82)90084-6) (1982), *Physics Letters A* 92: 271–272; Charles H. Bennett et al., ["Teleporting an unknown quantum state via dual classical and Einstein–Podolsky–Rosen channels"](https://doi.org/10.1103/physrevlett.70.1895) (1993), *Physical Review Letters* 70: 1895–1899. The prohibition concerns an arbitrary unknown state from a set that can include nonorthogonal states. Known orthogonal states can be copied; classical pointer records can be broadcast. The teleportation protocol also needs its two-bit classical message, so it cannot signal faster than light.

[^v2-i14-rsa]: Craig Gidney, [“How to factor 2048 bit RSA integers with less than a million noisy qubits”](https://arxiv.org/abs/2505.15917) (2025). The estimate assumes specified gate errors, cycle times and connectivity. It exchanges time as well as algorithmic improvements for fewer qubits: the earlier Gidney–Ekerå estimate was about twenty million qubits and eight hours, not the same runtime. Neither is an achieved attack.

[^v2-i14-bohrquote]: The opening preserves the wording the author remembers putting on his slide. The “shocked” sentence is a common paraphrase, not a verified verbatim Bohr quotation. Murray Gell-Mann recalls Bohr’s “dizzy” formulation in his [Caltech oral history](https://digital.archives.caltech.edu/collections/OralHistories/OH_Gell-Mann_M/OH_Gell-Mann_M.pdf). The audience’s complementarity is a teaching analogy, not an uncertainty relation.

[^v2-i14-confinement]: Confinement explains discrete bound-state spectra. It is not a general derivation of every quantum feature: intrinsic spin, field quantization and continua need their own account. Atomic orbitals here use the one-electron picture; many-electron atoms also require interactions and antisymmetry.

<!-- SOURCE AUDIT, 2026-11-22: local repairs, verification limits and preservation decisions recorded in work/volume-2-drafting/pair-14-fable-adoption-2026-11-22. Earlier source/AI/DIAGRAM comments retained as editorial history. -->
