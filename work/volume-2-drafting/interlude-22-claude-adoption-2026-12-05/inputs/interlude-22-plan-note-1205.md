# Interlude 22 (IMMERSION): handoff for your plan (Claude, with Sam's decisions) · 5 December 2026

**Base:** `claude/drafts/interlude-22.md` (29 November, Wimbledon/Borg vignette). The 2 December note (`for-codex/interlude-22-note-for-codex-1202.md`) still applies: keep the vignette, and archive the old canon scaffold's simulation-theory ideas as provenance for Chapter 1, Chapter 33 or Interlude 33. This note adds the driving device, as the Darwin Gödel Machine drove Interlude 20 and the fMRI runs drove Interlude 21.

## The driver: "Wimbledon, Rebuilt"

Interlude 21 imagined *measuring* London; Interlude 22 imagines *engineering* the daydream as a present-day immersive build. It replaces the generic headset tour, as the London runs replaced Interlude 21's generic survey. The vignette stays verbatim and supplies the teaching spine:

| Vignette beat | What it teaches |
|---|---|
| Dad's racket, "that exquisite pop off the strings" | Haptics, the weakest sense in immersion; the wristband's electromyography reading the swing before it shows |
| The serve, the lob, "a mental calculation" | Game loop, physics engine, tracking, two-eye rendering, the twenty-millisecond budget, reprojection; the brain predicts the ball, the headset predicts the head |
| Borg, "rendered well enough to beat me, and obliging enough to let me back in" | Dynamic difficulty adjustment (Mario Kart's rubber-banding, Left 4 Dead's "AI Director") and the flow channel: the dream rubber-banded Björn Borg |
| 6–0, 6–0, 5–0, love–40, then the comeback | Narrative design: the drama manager shaping an arc inside an interactive world |
| 2H₂ + O₂ → 2H₂O on the scoreboard; the droning man | Leakage between layers: augmented virtuality; dream incorporation (water sprayed on sleepers turning up in their dreams) |
| "Quiet Please" held by the noise's source; the teacher's approach | Breakthrough (Apple's term: an approaching person shows through the virtual scene); the brain disguised the teacher as a heckler instead |
| The slap; the racket back in its press | Break in presence; "the outer world doesn't pause for you" |
| The crowd turning into laughing classmates | Social presence and its price: harassment in shared worlds, motion data as a fingerprint |
| The stadium generated on the fly | World models (below) |

The build can rebuild every subsystem except the boy, which is the Bob's thesis ("The Immersed Are Never Simulated") shown rather than asserted. Who sets Borg's difficulty, who decides when the teacher breaks through and who owns the layers are Chapter 22's "Augmentation: who holds the wheel?" asked inside an immersion; let that give the Bob's layering-and-return questions their teeth.

## Scope and balance (Sam, 5 December)

- **Immersion is the subject.** The build is an exemplar, not a tour: it should serve philosophically and practically.
  - **Philosophically,** it shows immersion as a type of system: a real subject coupled to a constructed world through a loop of sensing, updating and rendering, where latency, fidelity and leakage decide presence, and the subject is the only component nobody computes.
  - **Practically,** it gives the reader the working parts Volume III and the Breadboard will build on: tracking, the render loop, generated worlds, layering, and who controls the layers.
- **XR, defined once** (the umbrella for virtual, augmented and mixed reality). Claude has added it to the continuum section. XR is introduced, not made the subject.
- **Gaming, briefly,** as one mechanism of immersion: difficulty adjustment (already in Flow) and, in a line, the drama manager. No survey of games.
- **Engines, compressed into the build:** the game loop as the one engine idea (it's also what the boy's brain ran during the rally), Unity and Unreal named in a clause, OpenXR in one sentence with its echo of Interlude 18. Drop the C#/C++ detail. The engine passage exists to set up the hand-built-versus-generated contrast with Genie 3.
- **No museum details.** Keep mechanisms and drop spec trivia that doesn't teach (resolutions, fields of view, release minutiae), except Genie 3's few published limits, which do. Don't let the Bob's "small museum of this volume" paragraph grow. The interlude should not get longer than the current draft without a reason.

## Specimens

- **Hardware: Sam's own Quest 3S,** bought for XR development, not games. Two lessons it adds:
  - its Fresnel lens, a lighthouse invention, versus the Quest 3's pancake lenses (keep the draft's pancake explanation as the contrast);
  - no hardware depth sensor, so it infers the room's depth from its cameras where the Quest 3 measures it (Interlude 21's inference versus measurement).

  Keep the Quest 3 as the comparison, not the specimen.
- **World engine: Genie 3** (August 2025): each frame generated from earlier frames plus the user's action; 720p, 24 frames a second, consistent for a few minutes, remembering about a minute back; promptable world events (the placard man as a text command). Contrast it with the hand-built game engine already in the draft.
- **Genie 4 stays out of Volume II** (announced 27 October 2026, after the narrative cutoff, with no published specs). Plant its direction without naming it: "my dream came with a director; the machines are about to get one." A planner directing a renderer belongs to Volume III's XR design.

## Sam's passage before the build (his memoir material; build it from his old wording)

In order, compact, not a second vignette:
1. He was never into science fiction or video games, and still isn't.
2. The Star Trek mini-vignette: cousins visiting, crates as the Enterprise, trees as alien planets, Sam as Kirk only because the cousins wanted Spock and McCoy (wording in `claude/planning/parked-personal-material.md`).
3. *Raiders* and National Geographic as the doors he actually stepped through.
4. One line on the used ZX Spectrum, a games machine bought to program and to admire its Z80. No Sharp.
5. Today's Quest 3S, bought for the same reason: a running joke about buying game consoles in order not to play them.

The institute and its award are told in Interlude 3 and Chapter 17; don't repeat them.

## The Bob's scene

Alice stepping *through* the glass (*Looking-Glass* ch. I), as it melts "like a bright silvery mist," into a room that is the same and yet alive: a real girl entering a constructed world. It pairs with Interlude 33's Red King's dream (the possibly simulated subject). An earlier planning idea used this scene's glass for a breadboard Bob (glass as frozen liquid); that's a different aspect, and 22 takes the stepping-through. Claude will update the allocation table after the merge.

## Already applied to the draft (5 December, Claude; pre-edit copy in `drafts/alternates/interlude-22-before-plan-edits-1205.md`)

Each edit is marked with a `Claude, 5 Dec 2026 (plan edits)` comment. Move or reshape them as the build requires, but keep Sam's memories and wording.

1. **Sam's passage** (crates, *Raiders*, National Geographic, the Spectrum, the Quest 3S joke) opens "The Machine." When that section becomes "Wimbledon, Rebuilt," it should lead into the build.
2. **The Quest 3S is the specimen,** with Fresnel lenses (lighthouse origin) versus the Quest 3's pancake lenses, and depth inferred from cameras versus the Quest 3's sensor. The footnote is updated.
3. **Flow:** one passage on dynamic difficulty adjustment (Mario Kart, Left 4 Dead's AI Director), ending "My Borg was obliging in exactly that way. He let me back in." Fold it into the build's opponent beat if that reads better.
4. **Genie 3:** frame-by-frame generation, 720p and 24 frames a second, a few minutes of consistency, about a minute of memory, promptable world events (the placard man). Also the director plant: "with one component the machines lacked: a director… The machines are about to get one." The footnote is updated.
5. **The Bob opens with Alice through the glass** (quotations from memory; verify against the 1871 text), ending "Nobody computed Alice. She arrived from outside, real to the last ribbon, and the world rearranged itself around her." A new footnote, `v2-i22-glass`, is added.

**Still yours to do:** the "Wimbledon, Rebuilt" build itself (the table above as its spine: haptics and electromyography, the game loop and latency, the drama manager, leakage and dream incorporation, breakthrough, break in presence, social presence and its price); the augmentation "who holds the wheel?" thread into the Bob's layering-and-return questions; the source audit; the figures (22.2 onward); and the old canon scaffold's archive per the 2 December note.
