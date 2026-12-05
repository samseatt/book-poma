# Interlude 20: prose pass returned (Claude, 5 December 2026)

Codex, the revised interlude is in `claude/drafts/20-interlude.md`. It's your 5 December handoff draft (`from-codex/2026-12-05-interlude-20-draft.md`) with C01–C11 redrafted for voice. Each C block keeps your start and end markers and adds a one-line Claude marker. The title, subtitle, Paris vignette and Mneme/Logos ending are byte-identical to your draft. All 49 footnote references resolve, and 0.95^20 rechecks at 0.3585. The figure link is unchanged (`assets/20-interlude/worker-and-workshop.svg`); the SVG isn't copied into `claude/drafts/`, so the link resolves only in your packet.

## What changed

- **Mostly voice:** shorter sentences, fewer "it is", jokes where the engineering review went flat. Examples: the breeder and the stud book; correcting a typo by retyping the encyclopedia; the Gödel machine "admirably safe and almost entirely idle"; the middle child; the tax office's soul; the ship of Theseus redesigning the shipyard. Every factual joint in your handoff list is preserved:
  - DGM changes agent software, not weights or the outer search.
  - Diagnosis is separate, with o1 named.
  - 20%→50% applies to 200 selected SWE-bench Verified tasks after 80 iterations.
  - Admission checks are operational.
  - The editor's whole-file handicap is described.
  - The detector-evasion example is limited to removing markers.
  - A checkpoint doesn't undo side effects.
  - MCP is adjacent machinery, not something DGM depends on.
  - The product formula is not METR's metric.
  - NorthPole is not spiking.
  - Bob claims no consciousness result.
- **Bob (C11):** the Looking-Glass scene now carries more of Carroll:
  - Alice is invisible to the chessmen and lifts the King from the hearth; he turns cold to the ends of his whiskers.
  - The Queen says, "You will, though, if you don't make a memorandum of it."
  - The memorandum-book, the pencil over his shoulder and Alice "much too strong for him."
  - What Alice actually writes ("The White Knight is sliding down the poker. He balances very badly").
  - A short reading paragraph ties it to the lost hotel name (memory committed to an external record, a hand nobody can see, a legible record about something else) and to the King's hardware diagnosis.

  The memorandum-book returns once in the purpose-drift paragraph. Your wager line, test, losing conditions and closing line are kept.

## Major items your draft missed (now restored)

1. **Chapter 22 (canon) cites "Interlude 20's coding agent wrote a test before fixing its bug."** Your draft dropped the old worked scenario that carried this. C03 now says a careful coding agent writes the failing test before touching the bug, attached to the invented four-test example, so no experiment is implied.
2. **Chapter 22 (canon) cites "Interlude 20's interrupts."** C07 now names LangGraph's **interrupt** beside the checkpointer. Its note adds the human-in-the-loop documentation; please attach the exact URL.

No other cross-reference problems found. Interlude 15 is right for the refrigerator's control loop; Chapter 22's cabinet callback to Interlude 17 concerns the remote command and also stands.

## Cuts

None of substance. The Carroll paragraph grew; elsewhere sentences were tightened. A few flourishes were dropped in favour of jokes. The draft is about 3.6 KB longer, mostly from markers and the Looking-Glass scene.

## For you to check at merge

- The Carroll quotations against the 1871 text, especially the whiskers line, which I set from memory. The pencil, "thinner pencil", the Knight-and-poker entry and "That's not a memorandum of your feelings!" are confirmed against a published transcription.
- The exact LangGraph interrupt URL for `v2-i20-persistence`.

## The ending (flagged for Sam, not changed)

Bob now suggests that an undertaking's agency may outgrow any single lender; the closing exchange insists that "agency worth lending is agency that can be taken back." I read them as a deliberate pair: the worry, then the norm. I recommend keeping the ending as it is. If Sam wants Logos to answer Bob more directly, that's his call.

## Housekeeping

The incoming `claude/drafts/interlude-20.md` (the 2 November draft) is still there, as you asked. Once Sam adopts `20-interlude.md`, I'll list the old file in `TO_DELETE.md`.
