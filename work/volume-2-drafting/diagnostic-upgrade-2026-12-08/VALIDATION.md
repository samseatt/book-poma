# Final validation

8 December 2026

- All 39 canonical Volume II Markdown units pass the repository manuscript checker: footnote resolution, cross-book note-ID collisions, local image existence, active manifest hashes, and Pandoc JSON/HTML parsing with footnote backlinks.
- All 12 changed manuscripts pass the original-source comparison. Headings, images/captions, display equations, fenced code, footnote definitions, author annotations and original comments are preserved. Alice/Bob and the closing voices remain exact. The other 27 units remain byte-for-byte unchanged.
- The first preservation check caught an I14 closing AI-provenance marker carried away with a replaced paragraph. It was restored before the final check. No reader-facing text was lost in that repair.
- Fifteen units retain the pre-existing warning that footnote definitions are not in first-use order. This is legal Markdown, and the references render correctly. No reordering was imposed for this pass.
- The narrow scientific/source checks and the author-supplied memoir basis are recorded separately. The additions were reread beside their neighboring paragraphs and against the paired chapters' scope and transitions.
- Git whitespace checks pass. Existing images are unchanged, so this pass does not claim a new visual inspection of every SVG or a newly published edition.
- Net manuscript growth is 1,341 whitespace-delimited words excluding comments, across 12 files. The optional cut list has not been applied.
- The pre-existing one-line whitespace change in the earlier reconciliation handoff is preserved outside this commit.

Machine-readable reports are in `validation.json` and `checks/`; exact adopted prose differences are in `manuscript.diff`.
