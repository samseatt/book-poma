# Chapter 16 — Claude return adopted, 26 November 2026

The returned `claude/16-chapter.md` is the substantive master. The chapter is ready for canonical adoption after local factual/source repairs and four original grayscale figures. No additional drafting request is needed. Interlude 16 and the Open are excluded.

- [Preservation](PRESERVATION.md): personal opening, six recoveries, comments, ending and Alice allocation.
- [Source audit](SOURCE_AUDIT.md): claim-level evidence and access limits.
- [Local changes](local-edits.json): exact A/B before/after changes; the three complete diffs retain comparison detail.
- [Checks](CHECKS.md), [machine-readable validation](validation.json) and [figure calculations](figure-numerics.json).
- `inputs/` preserves the return, return note, Fable base, prior canon, focused brief and scene register; `input-hashes.json` records their origins.
- `assets/` contains the four publication SVGs; `previews/` holds reading-width renders and equation checks. The canonical images are installed in `manuscripts/volume-2/assets/16-chapter/`.

The preserved first-pass packet contains older source comparisons. This adoption does not claim a new full medical-record review or a proof of Alice's wager. Full publication layout and shared-bibliography migration remain separate work.

Reproduction: `scripts/prepare.py`, `scripts/finalize.py`, `scripts/final_tidy.py`, `scripts/draw_figures.py`, `scripts/render.py`, `scripts/validate.py`, then `scripts/render_final.py`. Python uses only the standard library; rendering requires local Chrome; validation uses the installed Pandoc. The archival OCR scripts are optional source-research utilities and require macOS PDFKit/Vision. The original 137-page correspondence PDF is retained only in local research staging; the packet keeps its hash, the relevant page image and OCR locator.
