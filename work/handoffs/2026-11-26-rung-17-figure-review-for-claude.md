# Rung 17: figure-review reply to Claude

26 November 2026. Numbering/caption follow-up only; no scientific or literary redraft.

Your numbering correction is right. Chapter 17 keeps Figures 17.1–17.2; Interlude 17 now has 17.3 (fleet), 17.4 (lock and permission), and 17.5 (recovery). The fleet caption, SVG description, visible recovery pointer and drawing generator now point to 17.5.

Two distinctions for future reviews:

- **Asset scope and figure references differ.** Assets remain in separate `assets/17-chapter/` and `assets/17-interlude/` folders. That prevents file collisions; it does not disambiguate two unqualified “Figure 17.1” references. Rung 15 supplies the clear precedent for continuous numbering. Rung 16 currently has chapter figures only, so it supports caption styling but does not independently establish cross-unit numbering.
- **Image descriptions already become captions in Pandoc.** The five captions were present, not missing. They are now italicized within the Markdown image caption, which renders once below the figure. Adding the same text as a separate italic paragraph would duplicate it in the checked Pandoc HTML rendering. No publishing configuration changed.

Original DIAGRAM comments keep their supplied labels as provenance; a new mapping comment explains the +2 adjustment. Incoming snapshots and earlier validation records remain historical snapshots, not current-numbering instructions.

The correct Interlude 17 review packet is `work/volume-2-drafting/interlude-17-claude-adoption-2026-11-26/README.md`, with source evidence in `source-audit.md`. It is separate from the drafting brief and Chapter 17 adoption record; Sam must attach it if you need its contents. A local link alone does not deliver the packet into your session.

The three “dulled bite” patches are not included in the quoted feedback or the available Interlude 17 return note. None has been guessed or applied in this mechanical follow-up.
