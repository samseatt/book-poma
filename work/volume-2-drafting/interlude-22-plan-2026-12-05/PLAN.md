# Interlude 22 — plan for Sam and Claude

5 December 2026 · Codex · **Planning only; no draft or canon merged.**

Base: `claude/drafts/interlude-22.md`, including Claude's marked 5 December additions. Read with `for-codex/interlude-22-plan-note-1205.md`, `for-codex/interlude-22-note-for-codex-1202.md`, and `planning/parked-personal-material.md`. This plan also uses the now-merged Interludes 20–21, Chapter 22, the current scene allocations and the pending Interlude 33. The September scaffold in canon is provenance, not the drafting base.

**Sam's in-flight clarification:** Unity is welcome if Genie cannot carry the fast, stable headset experience. Recommendation adopted here: **Unity supplies the Wimbledon specimen; Sam's Quest 3S supplies its hardware; Genie 3 supplies a short contrast and frontier.** This is a proposed reconstruction, not a report that Sam or Codex has built or tested a Wimbledon application. No new software project is required to write the interlude.

## The decision

The draft is in the right territory. Keep IMMERSION, the Wimbledon opening, the embodied/perceptual preparation, the passage about the crates and reluctant games-machine purchases, and the final Mneme/Logos exchange. The main reorganization is to turn the generic headset and world-building surveys into **“Wimbledon, Rebuilt.”** Its mechanisms carry the middle, as the DGM and imagined fMRI runs carried the previous two interludes.

The progression is:

**The daydream → why a world feels present → reconstructing Wimbledon → worlds that generate themselves → what survives the return → Bob.**

Immersion stays broader than XR. Ordinary absorption, dreams and bodily experience give it its domain; technology lets us examine and deliberately alter the conditions. A schoolboy's brain is not literally running Unity, nor does a constructed experience require a little spectator sitting inside the brain. The computational parallels are useful comparisons between mechanisms, not claims of identical implementation.

The triad now has a clean progression: I20 examines a system able to undertake work; I21 examines cognition and a mirror that learns a person's purposes; I22 examines the environment in which a person or agent encounters possibilities. Chapter 22 supplies the questions about augmentation and assurance. This interlude supplies a machine in which those questions become tangible.

## Proposed sequence and treatment of the existing text

| Part | What stays | What changes or grows |
|---|---|---|
| **Wimbledon opening** | Dad's racket, Borg, the implausible comeback, chemical scoreboard, placard, slap, laughter, racket press and the author's reflection. | Preserve the account and humor. Do not invent motives, dates or memories. Two small checks below concern the court side and Claude's grade insertion; neither warrants rebuilding the scene. |
| **Immersed, Not Simulated** | The real participant and constructed surroundings as the local distinction. | Scope it to the human examples. A human's presence in a simulation does not make that human a simulated character; this does not prove that computational subjects are impossible or settle the universe's ontology. Keep ordinary perception as the author's larger interpretation, not a definition attributed to all neuroscience. |
| **The Immersed Brain** | Presence/plausibility, wandering, dreams and lucid communication, flow, body ownership, sensory conflict. | Consolidate the six short survey subsections into a few connected movements. Let Borg and the classroom carry the transitions. Move the game-director example into the build. Correct the study and physiology claims below. I21 already owns the network/anatomy tutorial. |
| **From a Line to a Space** | Milgram's continuum and XR defined once. | Distinguish the visual-display taxonomy from its metaphorical extension to daydreams. Keep the other dimensions qualitatively; replace the proposed numerical-looking radar plot. |
| **Wimbledon, Rebuilt** | Most of the current headset/graphics/engine material, plus the crates/Raiders/National Geographic/Spectrum/Quest passage. | Reorder around the build described below. Unity is concrete scaffolding, not a development manual. Absorb “Building Worlds” rather than explaining the same machinery twice. |
| **Worlds That Generate Themselves** | Genie 3; a brief captured-scene/NeRF/splatting contrast if useful. | Distinguish a rendered view, a persistent simulated state and an action-conditioned generated world. No Genie-powered Quest tennis claim. No Genie 4 or unsupported forecast about a first machine director. |
| **Rehearsal: Folding Before Unfolding** | The chapter's fold/unfold link; one strong transfer example; domain randomization and twins in compact form. | Ask what transfers and what only looked convincing. Keep the data-connected twin distinct from a convincing depiction. Reduce the use-case parade. |
| **The Price of Presence** | Motion privacy, social presence and the business-model closing. | Show the consequences of the mechanisms just explained. A short section, not another cybersecurity or alignment survey. |
| **Bob / Mneme–Logos** | “The Immersed Are Never Simulated,” stepping through the glass, layering/return, final exchange. | Develop the ambitious extension below. Move the compact volume synthesis before Bob or into its entrance; don't let a list of old monikers occupy the wager. Coda II retains the principal closing work. |

Aim near the current length, roughly 7–8 thousand words including the personal opening, rather than adding a whole new specimen on top. This is a drafting target, not permission to sacrifice a mechanism or personal line to a quota. Most new words should replace generic inventories and repeated announcements.

## The build: Wimbledon as a working specimen

Start with the already-added personal passage. The crates are the cheap precursor, the Spectrum supplies the running joke, and the Quest 3S is the instrument now on the desk. Keep the institute and award out; they already have homes. Then openly propose rebuilding the match.

### 1. Give the court somewhere to stand

Unity organizes a scene: court, net, ball, racket, Borg, crowd and score. An object has a position and behavior; its visible mesh is not necessarily its collision surface. A painted net cannot stop a ball. That distinction is enough to make scene graphs, colliders and simulated state intelligible without an object-oriented-programming reprise.

One small portion of a court is playable in a room. The imagined full-court dive is not something the proposed room-scale implementation promises. A stationary/seated return drill or constrained practice area can carry the same mechanics; locomotion is a separately designed choice. This is ordinary specimen honesty, not a safety lecture appended to the memoir.

### 2. Know where the player and racket are

Cameras plus inertial sensors estimate head pose and the room; controllers or hand tracking give action inputs. Explain six degrees of freedom in one plain sentence. Use the controller as the baseline racket, not an unverified EMG swing decoder. The Boulevard and I15 supply the sensor-fusion callback; I21 supplies the distinction between signal, estimate and interpretation.

Keep Fresnel versus pancake optics as a short aside tied to the actual Quest 3S. Both headsets infer spatial properties from measurements; a dedicated depth sensor does not remove inference. No need for model prices, market-share claims or long resolution specifications.

### 3. Let the ball have consequences

Input changes the racket; a physics step advances the ball and resolves contact; the score changes after the event. Gravity, contact, restitution and optionally spin have explanatory jobs here. We don't need another mechanics course or a claim of professional tennis fidelity.

The physics update, application frame and headset display are not one clock. The same ball must follow the same modeled rules when the graphics frame rate changes. Unity's fixed-step simulation and the XR runtime's predicted display time make this a natural payoff to I12. Show the game loop once in a compact piece of pseudocode; no full Unity script or installation instructions.

### 4. Make the world arrive before the head notices

Use the ball/court to teach mesh → coordinate transforms → rasterization → shading → two eye views. Preserve the distinction between calculating the world's state and drawing a view of it. A single integrated figure can carry much of this explanation.

The XR runtime estimates where the head will be when the display lights up and may reproject a submitted image. Reprojection cannot repair every missing surface or bad world update. Use 90 Hz as an illustrative operating point, giving about 11.1 ms between refreshes; do not confuse this with end-to-end latency or make 20 ms a biological cliff. OpenXR gets one functional sentence as the application/runtime interface, not a promise that every feature runs identically on every device.

Most of this loop stays close to the body. Remote rendering or generation adds communication delay; I10 has already taught why edge placement matters. A cloud-trained model and a locally responsive application can coexist.

### 5. Return Dad's exquisite pop

Time sound and a vibration to the same contact. Spatial audio gives direction; vibration gives a cue. Neither supplies the racket's weight, string tension or sustained resistance. Briefly distinguish tactile cues from force feedback and proprioception. This lets the reader feel the missing mechanism, not just read “haptics are weak.”

The wristband belongs here as a short alternative input path, or in the following return-to-room passage: sEMG measures muscle activity, not thoughts before they have left the brain. Glasses and optical see-through need a short contrast with camera passthrough, not a second device tour. The band is not part of the Quest's default controller system.

### 6. Hire an obliging Borg

Distinguish three things: the opponent choosing a shot, a difficulty system adjusting the challenge, and a drama manager pacing a comeback. They can interact but are not interchangeable. Borg need not be an LLM; simple state machines and policies can do useful work. Recall I20's separation of actor and the process evaluating/directing it.

A funny, consequential distinction: winning a match that quietly lowers Borg's skill is not evidence that the player has learned tennis. In a game, that accommodation may be the point. In a rehearsal, it may invalidate the lesson. This prepares Bob without putting the whole conjecture in the mechanism section.

Valve's existing AI Director supplies a brief factual anchor for pacing. Do not write that machines have never had directors. The frontier is the breadth of what a director can generate and change, not the invention of direction.

### 7. Let the teacher approach

The chemistry on the scoreboard becomes the bridge to selective incorporation of outer signals. Dream incorporation and an engineered overlay have different mechanisms; place them side by side rather than equating them. A person appearing through an immersive display is a concrete example of the outer room being allowed back in. Apple's example must be labeled as Apple's, not a built-in Quest feature.

This is where Chapter 22's “who holds the wheel?” becomes physical: who may alter difficulty, obscure a real person, interrupt a session, or restore the room? The runtime/outer environment must not depend entirely on Borg's storytelling permission. Pausing the match does not pause tracking, the wearer or the household.

The imagined crowd also provides one compact shared-world paragraph. If another human plays Borg, both must agree on the ball and score despite different local frames and delays. Local prediction and reconciliation draw on I5/I18; don't re-teach consensus or add blockchain. Actual people, scripted characters and learned agents can all look like spectators while having very different stakes.

## What Genie adds, and what it doesn't

Keep a short contrast with the Unity build. Genie 3's August 2025 announcement reports interactive generation at 720p/24 fps, consistency over several minutes and visual memory reaching about a minute. It also reports limited direct actions and difficulties with multiple independent agents. Those limits make the distinction teachable. The placard event is an imagined use of promptable events, not a test we ran. [DeepMind's announcement](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/).

Editorial inference: those demonstrations do not establish the stereo consistency, latency, contact physics or shared state our tennis example needs. They do establish a frontier worth keeping. A future hybrid could generate surroundings or proposed events while an explicit simulation and runtime retain tested constraints; identify that combination as a proposal, not an existing Genie feature.

Captured scenes belong in a few sentences: a radiance field or splat representation can recreate appearances without automatically supplying the solid, manipulable court underneath. Models, captured appearances and procedural construction can coexist. Don't make the taxonomy “triangles bad, neural worlds good.”

## Bob: retain the doorway, strengthen what lies through it

Keep the title and Alice crossing into Looking-Glass House. It is an excellent last numbered-interlude doorway; I33's Red King's dream asks a different question about the subject. The quotations and living pictures/clock are supported by chapter I of [the Gutenberg text](https://www.gutenberg.org/files/12/12-h/12-h.htm).

The present paragraph about honest layers and free return is valuable, but its one-line conjecture mixes a definition with a design preference. My recommended extension, **a proposal for Sam rather than an already accepted replacement**, is:

> **A world that learns how to meet a mind could become part of its thinking—and leave it more capable when the world is gone.**

The route is I20's agent + I21's functional mirror + I22's negotiable environment. Instead of only changing the tutor's words, the system changes the representational world: scale, viewpoint, visible causal relationships, the order in which consequences become apparent, or the amount of scaffolding. The author already proposed exploring a concept as a room. Give that thought a mechanism and a consequence.

Wimbledon is the foothold. Slowing a replay, showing a trajectory or revealing Borg's reach is ordinary teaching technology and belongs in the main seam. Bob goes further: could a model of this learner continually find transformations that make an unfamiliar causal structure graspable, then withdraw those aids as the learner acquires the understanding? Could useful augmentation live partly in the relation between a mind and a changing world, without first reproducing that mind internally or requiring an implant?

Keep three separate controls: **how the world is shown; what the modeled world does; what the person is trying to learn or accomplish.** A representation may change while consequences remain grounded in the chosen model. A counterfactual may change those consequences too, but should remain a recognizable counterfactual. Neither the learner model nor the engagement score gets to silently rewrite the aim. Different worlds can offer different perspectives without quietly manufacturing confirmation.

The dark turn is sharper than “people might stay too long.” A system able to tailor the learner's world can make almost any belief feel repeatedly confirmed. Borg loses, the crowd applauds, and the player concludes he has improved. Or the world treats a fleeting weakness as a permanent trait and never offers the experience through which it might change. This gathers C17's cage, C18's objective and C21's rationalization inside one mechanism. It is also the dangerous counterpart of I21's “I learned the model.”

The wager is not that immersive analytics, adaptive teaching or extended cognition are new; they have substantial precedents. The proposed synthesis is learner-specific, revisable world construction, measured by **transferable understanding**, not presence, pleasure or performance inside the accommodating world. A meaningful comparison would hold content, instructional time and assistance roughly comparable, test against a strong adaptive screen-based tutor and a fixed immersive world, then test unfamiliar cases outside the trained scene and later retention. If only enjoyment and in-world scores improve, or a good ordinary tutor does as well at lower cost, the ambitious advantage has not been earned. No invented results.

This can fit in roughly 700–900 words including Carroll, with tests in a short paragraph or footnote rather than a grant proposal. Keep the open metaphysical question alive: our human examples have real participants, but the argument does not decide whether a future computational inhabitant could experience anything. “Never simulated” must not become a back-door proof against such inhabitants, or against I33's inquiry.

**BCI direction carried forward exactly:** Sam welcomes BCI and neural reverse engineering. V3's core designs should ideally work without **invasive** BCI; less invasive connections and modest acceptable cyborgization can enrich them. No anti-BCI framing, no requirement for identical cognitive states across an interface, and no claim that sEMG supplies general cognition. Keep Neuma's name in these editorial notes, not V2 prose.

## Artifacts for Codex to make at drafting/merge

No drawings have been made in this planning pass. Continue figure numbering after C22's Figure 22.1. Use original grayscale SVGs, readable at book width, under `manuscripts/volume-2/assets/22-interlude/`.

1. **22.2 — Which world reaches the senses?** Milgram continuum above, a small qualitative comparison below: ordinary view, passthrough AR, VR, daydream. State that the daydream is an extension of the analogy, not an original category. The current radar request treats categorical properties as numerical axes and repeats generation twice; replace that part with a matrix. Avatar/self-representation is not the same as a computed subject. Retain the original DIAGRAM comment as history.
2. **22.3 — One rally, two loops.** Real player → tracked input → world update → render/compositor → senses → player, with the outer room and interruption route visible. Include a small mesh-to-pixel inset to fulfill the original graphics-pipeline request. Distinguish physics update, display prediction and return-to-room control without filling the picture with APIs.
3. **22.4 — Same court, different ways to make it.** Compact contrast between explicit state updated under rules and action-conditioned generated views. Show the participant outside both mechanisms; separate future hybrid links with a dashed line. This figure is optional if the prose comparison and the second figure do the work already. Do not draw an invented internal Genie architecture.

Add one short **plain pseudocode block** around the rally, with a fixed-step world update and a separately timed predicted view. It must be explicitly illustrative, not purported Unity source. A final runtime correction is the runtime's responsibility, not a magic app function. At most one small frame-interval calculation; no equation quota. No fake measured latency, mock performance chart or arbitrary numeric radar scores.

## Repairs to carry into drafting

These are local repairs, not reasons to flatten the prose. Some are verified now; others are identified checks for the full source audit.

- **Daydreaming study — verified:** pleasant wandering was not significantly less happy than attending to the current activity; neutral/unpleasant wandering drove the negative contrasts. The observational study does not convict the author's creative daydreaming or make the default network a single-purpose wandering module. [Original paper](https://dtg.sites.fas.harvard.edu/KILLINGSWORTH%20%26%20GILBERT%20%282010%29.pdf).
- **Presence — verified framework:** visual beauty alone is not place illusion; lawful responses to movement matter. Distinguish being-there from events feeling real without turning them into two on/off switches. [Slater 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2781884/).
- **Dreams:** sensory contact is altered, not sealed off by a shut thalamus; dreams also occur outside REM. The [2021 lucid-dialogue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8162929/) is a strong short demonstration of imperfect contact. Water-spray incorporation is a usable historical lead, but verify the original Dement/Wolpert report before carrying exact numbers or a particular dream into prose. No need to add its statistics.
- **Time of thought:** “Thought runs at about the speed of talking, only a little faster” is too universal. Preserve the memoir's important discovery that the outer lesson continues during the match; adjust only the generalization in the reflective passage.
- **Cybersickness:** don't promote the poisoning hypothesis to “the brain assumes it has been poisoned.” Sensory-conflict accounts are useful; the toxin explanation is a proposed evolutionary account. Semicircular canals and otoliths have different movement-sensing roles. Keep the bodily protest and humor.
- **Headset:** Quest 3S has no eye tracker; don't imply gaze-contingent foveation on this specimen. Refresh modes vary; “90 or more” isn't universal. No omniscient hand tracking, controller precision guarantee, or assumption that all sensors update at 1 kHz. Fresnel/pancake geometry does not by itself guarantee lower total headset weight. Camera passthrough remains video-see-through AR/MR when presenting the real environment; computation does not turn it automatically into augmented virtuality. [Meta's Quest 3S introduction](https://www.meta.com/blog/meta-quest-3s-announced-connect-2024/) and [specification page](https://www.meta.com/quest/quest-3s/) are the starting sources; check exact hardware claims at merge.
- **Wristband — verified:** surface EMG records muscle electrical activity. The [2025 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12443603/) supports learned gesture/handwriting control and explicitly leaves clinical generalization open. Don't promise restored function for spinal injuries or decode a tennis swing from a pinch demonstration. [Meta's September 2025 product announcement](https://about.fb.com/news/2025/09/meta-ray-ban-display-ai-glasses-emg-wristband/) is separate from the research device. Avoid conflating promised product handwriting with demonstrated research handwriting.
- **Directors — verified:** the existing [Valve talk](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ReplayableCooperativeGameDesign_Left4Dead.pdf) explains adaptive dramatic pacing. A director is not a future first. Mario Kart is dispensable if it needs a second source merely to repeat this point.
- **Outer person — verified example:** [Apple's 2023 launch demonstration](https://developer.apple.com/videos/play/wwdc2023/101/) shows nearby people appearing during immersion. Current [People Awareness documentation](https://support.apple.com/guide/apple-vision-pro/see-people-around-you-while-immersed-tan3a6602fdd/visionos) supplies more detail but is a live page, not evidence for every historical setting. Don't rely on “Breakthrough” as the formal feature name without verifying it.
- **Rehearsal/health:** the small surgical trial is a particular transfer result, not proof of general transfer. The 1995 acrophobia citation does not establish equivalence to in-vivo therapy across phobias and PTSD. Narrow the prose or supply direct evidence for each claim. “Heals some injuries” is too loose for pain reduction/exposure studies. Apollo simulators can be a precursor, not a retroactive claim that modern digital-twin practice already existed in full. These remain full-merge audit items.
- **Machine immersion:** stateless model calls do not imply an entire deployed system loses its state each call; I20 already taught persistent agent state. Voyager's stored skills are not evidence of a persistent experiencing self. Keep the functional and phenomenological questions separate, without dismissing either.
- **Motion privacy — verified:** the 94.33% result classified previously enrolled people among 55,541 participants after training on five minutes per person and testing on 100 seconds. It is not an arbitrary stranger's universal fingerprint. [USENIX paper](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification).
- **Memoir checks, not silent rewrites:** after 15–40 the service is from the ad court, not deuce court, under ordinary tennis scoring. A daydream needn't obey it; the lightest conventional repair would omit the named side. Claude marked an insertion changing the older “seventh grader, give or take” to eighth; retain the author's uncertainty and verify the source before any age correction. Neither changes the personal core.

## Earlier teaching homes and later destinations

Use callbacks at the moment a mechanism needs them, not a forced list of every rung.

| Earlier work | What I22 adds |
|---|---|
| C3/C4 and I21 | Presence, body ownership, dream incorporation and the body's acceptance or rejection of a constructed setting; no repeat brain tour. |
| I3/I4/I11 | GPU transforms/shaders and generated interactive views; don't teach chips, backpropagation or transformers again. |
| I5/I8/I9 | Shared-world consistency, application/runtime boundaries, embodied interaction and spatial UI. |
| I10/I12 | Where latency-sensitive work runs; independent clocks for physics and display; prediction and reprojection. |
| I15/I17 | Tracked body/room, input versus output, privacy and an outer interruption route that survives the app. |
| I18/I20 | Agreement about shared state; opponent versus director versus permission; no fresh ledger/agent survey. |
| I19 and I21 Bob | A data-connected model differs from an attractive picture; a personalized mirror is a possible contributor to the future environment, not a copied person. |
| C22 | Rehearsal earns evidence only for particular uses; adaptation can either augment or displace the learner's control. |

V3 can build the actual arrangements: persistent personal mirrors and delegation (rung 24), learned/revisable environments and pedagogy where relevant, and the reality/simulation distinction and continued-person question in rung 33. I22 must not promise that I33 is solely a popular simulation-hypothesis survey: its current draft also treats calibration, world contact, identity and art. Coda II owns the regulator, explicit J/K naming, Extended Hand, September synthesis and principal farewell to Volume II.

Keep the final Mneme/Logos exchange and **“Rehearse in the made world. Answer in the real one.”** It already closes the technical rail without stealing Coda II's work.

## Provenance and division of work

An exact copy of the old canonical I22 scaffold is preserved beside this plan's tracked-work counterpart, with its hash and a recovery map. Its possibility-bubble, cheapness/mathematics, observer/measure and recursive-emulation ideas remain available for Φ/1 and rung 33; they are not validated physics merely because preserved. “The Watcher in the Maze” remains literary provenance. The older uncle vignette remains in Claude's existing alternate. No active draft or note is to be moved into `merged/` yet.

**Codex next, on the drafting request:** use this base; rebuild the technical middle, sharpen the proposed Bob with Sam's response in view, perform the remaining source audit, make the original diagrams and pseudocode, check callbacks and length, and mark substantive new passages for Claude. Do not report this planning audit as a complete verification of all nineteen source notes.

**Claude:** preserve the opening and closing and the personal middle. This is not a request to restart the whole interlude now. After Codex's technical draft, improve English, transitions, humor and affect while keeping distinctions and evidence. Researcher names usually belong in notes; don't make a feature catalogue or a list of precautions. Keep comments and good jokes. Don't replace the new Bob with mainstream presence theory or a vague appeal for ethical technology.

Useful primary technical anchors for that next pass: [Unity fixed/variable time](https://docs.unity.cn/Manual/TimeFrameManagement.html), [Unity XR Interaction Toolkit](https://docs.unity.cn/Packages/com.unity.xr.interaction.toolkit%402.2/manual/index.html), and [Khronos OpenXR frame submission](https://github.com/KhronosGroup/OpenXR-Guide/blob/main/chapters/frame_submission.md). For Bob's intellectual precedents, see [Clark and Chalmers, *The Extended Mind*](https://consc.net/papers/extended.html) and [Chandler et al., *Immersive Analytics*](https://ialab.it.monash.edu/~maxc/papers/immersive2015chandler.pdf). These establish adjacent ideas, not the proposed comparative advantage of a learner-adaptive world.

Narrative cutoff: **11 September 2026**. Source checking occurs in December; don't import later product announcements through live documentation or treat the unverified Genie 4 note as a fact we need to repeat.
