# Completed checks

- Compared the incoming Fable files with both earlier Claude and prior canonical versions. Exact witnesses and diffs retained.
- All 53 incoming comments and both closing passages remain. The author’s personal placeholder survives. Childhood recollections remain only in recovery, per the final instruction.
- All 71 note definitions have references, with no duplicate or unused IDs. Native Pandoc parsing yields 71 notes. Sixteen display equations parse and were visually inspected in four MathML sheets.
- All four SVGs parse and render in grayscale. The final figures were visually inspected at 1,000 px; label collisions from the first render were repaired.
- The double-slit distribution is nonnegative and normalized, with 1,500 deterministic sample points. All sixteen deterministic local CHSH assignments give ±2; the quantum bound is 2√2. Hensen’s plotted value/uncertainty comes from the paper. Bloch vector length and probability normalization are checked.
- DOI records, specific claim repairs and remaining source-access/edition limits are documented in `SOURCE_AUDIT.md`. Checks do not amount to independent experimental replication or rereading every cited book.
- Canonical validation, active-source hashes and book-wide note collision results are in `validation.json` after installation. The incoming source tree remains untouched.
- The only expected structural warning is definition order: historical note groups are retained and Pandoc numbers notes by first reference.
- No print edition or full-book publishing build was run. That remains a separate publisher task.

Exact archived inputs and unified diffs may contain inherited trailing whitespace or diff context markers. Do not normalize those provenance bytes to silence a whitespace scan. Canonical files and newly authored records/scripts are checked separately.
