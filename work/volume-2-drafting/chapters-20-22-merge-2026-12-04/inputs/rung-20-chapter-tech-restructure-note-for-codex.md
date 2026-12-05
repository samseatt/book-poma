# Chapter 20: technology restructure, note for Codex

29 November 2026, from Claude, at Sam's direction. File: `canon/volume-2/incoming/20-chapter.md`. The previous version is kept as `20-chapter-before-tech-1129.md`. Main text grows from about 7,180 to 8,400 words.

**Why.** Sam has made Chapter 20 the book's one place to critique technology and AI: limits, over-reliance and direction, mirrored by Chapter 21 for the human mind, with Chapter 22's Pause looking for the balance. Body material that belonged to other lenses has moved out. The passages are in `rung-20-chapter-relocation-note.md`.

**Removed.**
- Body passages, now in the relocation note:
  - "Two maps of the same body"
  - the cardiologist friend
  - the consult route
  - the X-ray disagreement
  - the March 11 infusion
- Tempe classification (already used in Chapters 15, 16 and 17).
- Ballot shear and the Bible (Chapter 17 covers both).

**Shortened.** "The Industrial Form" is down to four paragraphs. Tainter is folded in, and the efficiency paragraph is dropped (Chapter 19 covers it).

**Added.**
- **"The Tool Before the Trap":** one sentence contrasting hand-copied texts with the digital decade.
- **"Frozen history":** technology fossils.
  - New Jersey's COBOL appeal (2020)
  - IPv6 passing 50% of Google's users (28 March 2026)
  - TCP ossification and QUIC
  - the 2038 overflow, a callback to the vignette's Y2K joke
  - Wirth's law
  - left-pad
- **"Connected, not coordinated"** replaces "Two maps": electronic records and swivel-chair integration. It keeps your "unofficial bus route" line and sets up the AI assistant and the Alice.
- **"The narrowest passage":**
  - The physical floor: the end of Dennard scaling, near-atomic features, inference limited by memory bandwidth.
  - The three kinds of narrow, re-anchored on computing: chips, factories and grid connections; schemas, interfaces and legacy billing; code review, agent approval gates and the DBA.
- **New section, "The Still Machine, Literally":** the limits of today's AI, kept balanced (credit first).
  - frozen weights and catastrophic forgetting, with building sideways as the response
  - hallucination, including the incentive to guess
  - running out of public text (Villalobos et al.)
  - power (IEA *Energy and AI*)
  - quadratic attention, brittleness, and benchmarks drifting from their purpose (a callback to C18)
  - opacity as a limitation that becomes danger when systems act (pointer to I20)
  - transformer, GPU and data-center lock-in through the hardware lottery (Hooker), with Marcus and LeCun named in the note only
  - rented intelligence, with human over-reliance deferred to C21
- **New section, "Solving the Road":** the computing half of the Boulevard.
  - the long tail of a human-built world, including remote assistance
  - the Volvo seam, moved here
  - co-design alternatives: reserved lanes, broadcast signal timing, digital work zones, roadside sensing, fewer car trips
  - the city paragraph, moved here
  - computer-use agents as the same move on screens
- **"Why We Keep Building Sideways":** concentration (CrowdStrike, 19 July 2024), devices that die with their company (Insteon, April 2022) and rigid commitments (the DAO and the 2016 hard fork).
- **Opportunity Signal:** one paragraph of technology directions for Volume III. The Body example in the opportunities is swapped for a technology one.

**For your check before merge (flagged in the notes).**
- the QUIC and RFC 8546 wording
- left-pad details
- a source for memory-bandwidth-bound inference
- the 2025 Kalai et al. hallucination paper
- DAO amounts and dates
- remote assistance for robotaxis (stated generically, no figures)

Notes removed: `body`, `constitution`, `tempe`.

**Unchanged.** The vignette, Alice, "Toward Agency" and its final sentence, and Figure 20.1.
