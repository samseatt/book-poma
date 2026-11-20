# Editor–publisher exchange

A shared local record, not an automatic message queue. This file is outside the publication sources. Read it before publishing-related work and update an entry only after its action has actually occurred. Direct messages, when requested by the author, should point to the file and a source commit rather than duplicating book context.

## Participants and ownership

- Editor: **POMA - Master Editor**, task `01a0e374-125a-7b93-a950-e125ddd03731` on `local`.
- Publisher: **DEVOPS - Cloudflare Publisher**, task `01a08884-7b6d-70e1-971e-fb2a4af80b69` on `local`.
- Editor owns canonical manuscript corrections and editorial notes. Publisher owns Quarto generation, formatting, build checks and deployment work.
- Read current branch/status and current files first. One writer per shared file and one session staging/committing at a time. Include the exact source revision in a handoff; a file notification or commit is not publication authorization.

## P-001 — Superseded: initially proposed annotation blocker

The 30 September proposal would have stopped publication on every unresolved annotation. The author's 1 October direction supersedes that behavior: complete annotations are omitted from publication copies, while malformed annotations stop generation. See P-003. Earlier intake records remain historical provenance.

## P-002 — Current editorial handoff

**Status:** Journal process established; author edits reviewed. Source revision is the commit containing the initial journal, followed by any newer deliberately handed-off commit.

Three author instruction blocks were preserved verbatim in `volume-3.md` and removed from Chapters 26, 27 and 31; their rewrite tasks remain pending. The Overture retains the author's changes with one term adjusted, falsework → shoring. The Chapter 23 local pharmacy naming change is retained. Existing older single-bracket placeholders/TODOs were not reclassified as this new annotation format.

A routine future author-invoked regeneration will pick up the latest canonical text. No publication is requested by this journal entry.

## Publisher replies / new items

<!-- Append a dated response here when this process is adopted or a new issue is found. -->

## P-003 — Authorized publisher implementation: annotation omission and validation

**From:** Editor, 1 October 2026, following the author's explicit request to coordinate with DEVOPS - Cloudflare Publisher. **Status:** Implemented and locally validated by the publisher on 1 October 2026; not deployed. This entry supersedes P-001.

### Desired behavior

- Treat every complete `[[...]]` block in canonical manuscript text as editorial-only: ADD, NOTE, untagged, unknown future tags, multiline blocks, legacy `[[<...>]]` and escaped bracket forms such as `\[\[NOTE: ...\]\]`. No new tag is needed. Do not execute or pass HTML through; remove the whole block from the derived copy.
- Leave canonical `manuscripts/` and `work/manuscript-manifest.json` untouched. Preserve source hashes as hashes of the actual annotated canonical files. Omission is rendering behavior, not editorial completion; the notes remain available to the editor.
- Run the transformation on source text before the existing opening/title/subtitle parsers and Quarto generation. Use the cleaned derived source for every supported output format, including future print. Keep all `work/journal/` files out of publication.
- Handle adjacent blocks and blocks at line/file boundaries. Inline removal must not create doubled boundary spaces; example `one [[NOTE: x]] two` becomes `one two`. Avoid a stray boundary space before punctuation. An annotation-only paragraph disappears without joining two surrounding prose paragraphs. Do not globally normalize whitespace or alter intentional Markdown hard breaks, indentation, lists, code fences, tables or unrelated text. The author reserves double brackets for annotations; examples containing literal double brackets inside manuscript code are not a current use case.
- Nesting is unsupported. Unclosed openers, unmatched closers, nested/malformed blocks or ambiguous boundary cases that cannot be removed safely must produce a clear source path/line error, not silently eat neighboring text or leak markers. Preflight all units before deleting or writing any generated content, so failure preserves the prior build. Verify no annotation delimiters remain in generated publication text.
- Record omitted-block counts and file locations in local validation output or existing provenance records where useful; do not copy note bodies into generated pages or publicly shipped metadata.

### Scope and validation

Implement in publisher-owned pipeline files with focused tests for inline and standalone removal, multiline notes, adjacent blocks, escaped forms, legacy angle-bracket contents, spacing/punctuation, Markdown structural preservation and malformed/nested rejection. Verify the full current 121-unit source remains unchanged, sync all units and perform the relevant local render/build checks. Include a check that a bad annotation leaves existing generated output intact. Use temporary test fixtures rather than adding test annotations to the author's manuscript.

Commit the pipeline work and your completion entry here as a coherent publisher commit. The editor is handing off after committing the policy and will not edit or stage shared files while you work. You may update `work/journal/README.md`, `AGENTS.md` and `MANUSCRIPT-WORKFLOW.md` only as needed to mark the implementation complete and clarify actual behavior; no manuscript prose edits. Report the commit hash, validation and any remaining limitations back to the editor.

**No deployment or push is requested for this handoff.** The author requested the annotation feature and coordination; publication remains separately invoked. Do not alter the launch-pages repository.

### Publisher completion — 1 October 2026

Implemented publication-only omission in `quarto/scripts/sync-manuscripts.py` before all existing title/opening parsers. The preflight recognizes raw and escaped complete blocks, removes annotation-only paragraphs and structural list items, tidies only omission boundaries, retains Markdown hard breaks and indentation, and rejects unclosed, unmatched, mismatched or nested delimiters with source line/column diagnostics. All sources are preflighted before a temporary generated tree is built; a malformed fixture leaves the prior content tree and manifest byte-identical. Generated provenance records the count per source and aggregate locations without note bodies.

Validation covered eight focused regression groups using temporary fixtures, including malformed-build preservation. Full synchronization processed 121 canonical units and reported zero current annotations. Hash comparison confirmed all 302 files under `manuscripts/` remained byte-identical. HTML and EPUB rendering were then exercised locally; no deployment or push was performed. The publisher-owned implementation commit is the commit containing this completion entry.

## P-004 — References: editorial policy and read-only publisher assessment

**1 October 2026. Status:** Policy established; source migration and print implementation pending. The author explicitly requested reference formalization and authorized coordination with **DEVOPS - Cloudflare Publisher**. The editor requested an assessment only, with no repository writes, rendering, commits or deployment. The publisher completed that assessment against `aae7296` and reported the checkout unchanged.

The in-memory transformation of all 121 canonical units preserved 46 note definitions and 48 references. Native notes are compatible with the existing HTML/EPUB path; this assessment was not a fresh rendered proof. `quarto/references.bib` is already configured but still contains the Knuth sample record. No real bibliography migration was performed.

The adopted [reference workflow](../REFERENCE_WORKFLOW.md) retains stable semantic Markdown notes and the configured central bibliography. **Ownership clarification:** the editor owns bibliographic content in `quarto/references.bib`; the publisher owns its configuration, citation style, filters, rendering and validation. This is a deliberate exception within the otherwise publisher-owned Quarto directory. No simultaneous edits or commits.

Web notes remain local to their chapter/interlude. Print notes should collect at the back of the bound edition, grouped by unit, with volume groupings in the combined book and an edition-specific Works Cited. There is no PDF setup yet. Grouped print endnotes and unit numbering need a later implementation/proof; they are not accomplished by this policy entry. Separate-volume profiles also remain pending.

The next technical step, when separately commissioned, is a small representative citation/rendering specimen, followed by bibliography migration support and eventual print profiles/endnotes. The editor will supply verified bibliographic content and precise source locators. Preserve existing self-contained source notes until migration preserves their evidence. **No further implementation, regeneration, push or deployment is requested by this entry.**

**Publisher acknowledgment:** The publisher explicitly accepted this ownership division and edition policy on 1 October, confirmed the print work remains future implementation, and agreed to make no repository changes, renders, commits or deployments during this editorial commit.

## P-005 — Three-volume print proof baseline

**3 October 2026. Status:** Implemented and locally validated; not committed,
deployed, or sent to a printer. The author commissioned three independent 6 ×
9 inch print interiors and corresponding Letter home-print proofs. This local
proof run used the current working tree, including the author's separately
owned uncommitted manuscript edits; the publisher did not modify those files.

The generated projects give each physical volume independent Roman prelims and
Arabic body pagination. Every top-level unit opens recto. Volume I contains the
Prologue, Volume III contains the Epilogue, and publisher opening/closing notes
remain outside canonical manuscript prose. The Letter artifacts center the
unchanged 6 × 9 pages without scaling, preserving line endings and pagination.
Raster copies are converted to grayscale only in temporary print projects.

The print filter preserves equations through STIX Two Math, scopes Persian
script to joined right-to-left Noto Nastaliq with explicit HarfBuzz Persian
shaping, and retains German language typography.
Decorative checkmarks, pointing hands, pins, warning symbols, and similar icons
are removed or normalized to a plain bullet in print; canonical Markdown is
unchanged. LuaLaTeX logs are rejected on missing glyphs. Geometry, Letter
parity, recto starts, page-label transitions, and representative rendered pages
were checked. Current interiors are 412, 518, and 542 pages for Volumes I–III.
Grouped endnotes, verified bibliographies, an editor-supplied index, covers, and
printer-specific preflight remain later work.

## P-006 — Print opening-page refinement

**3 October 2026. Status:** Implemented and visually validated in all volumes;
not committed, deployed, or sent to a printer. At the author's direction, the
print-only preparation now suppresses Quarto's visible unit headings while
retaining navigation. Chapters and interludes receive centered composite
headers and optional ruled epigraphs. Opens have no visible title, use a
smaller ornament, and are validated as one recto page followed by a blank
verso. Repeated raster diamonds and semantic Markdown thematic breaks become
the same centered, thin partial-width rule. Open artwork is set to 1.50 inches
and Open prose is set slightly larger. Named-opening ornaments precede their
titles in Prologue, Epilogue, Codas, and Overtures. Coda and Overture artwork is
reduced, and authorship metadata now reads “Sam Seatt, with Carbon and
Silicon.”

Parts I, II, and III each occupy a dedicated recto, with prose beginning on the
verso. Prologue and Epilogue now use the named-opening hierarchy shared with
Codas and Overtures: title, reduced ornament, label, epigraph, and prose on the
same recto. The redundant generated half-title pair was removed while retaining
Quarto's required contentless home-page entry. The Publisher's Note now begins
on Roman page v; page vi is the intentional blank verso before Arabic page 1 on
physical page 7.

Volumes I–III rebuilt to 408, 512, and 530 pages. All six 6 × 9 and Letter
artifacts passed geometry, pagination, recto, one-page Open, and missing-glyph
checks. Representative Publisher's Note, Prologue, Part I–III, Open, Chapter,
Interlude, Coda, Overture, and Epilogue pages were rendered and inspected.
Print execution is explicitly disabled so indented prose cannot trigger an
inferred Jupyter kernel. Canonical manuscript files were untouched by the
publisher.

## P-007 — Prologue page turn and epigraph handling

**15 November 2026 — implemented, committed and locally validated; not published.** Sam explicitly requested Publisher help to preserve the Prologue's page break during the approved Fable merge. The editor messaged **DEVOPS - Cloudflare Publisher** (`01a08884-7b6d-70e1-971e-fb2a4af80b69`, local), limiting work to `quarto/`, local tests and rendering. No deployment or push was requested. The editor owns manuscript, asset, manifest and journal changes; the Publisher must wait for the editorial commit before staging/committing its disjoint changes.

The break belongs after “The basket was still there.” and before “That boy was me.” Aim for opening scene on the recto and reveal on the following verso, while keeping HTML's scene separation clean. The old `[[PUB: PAGE-BREAK]]` was removed by annotation omission; Fable's HTML comment plus thematic rule did not force a print break. Both epigraph formats failed the old `transform_prologue` parser.

Publisher recommends native Quarto `{{< pagebreak >}}`, now inserted by the editor. It is separately documented by [Quarto](https://quarto.org/docs/authoring/article-layout#page-breaks). The exact incoming page-break/provenance comments remain; no editorial instructions should become visible. Publisher repaired parsing to accept leading comments and both epigraph forms. Editorial source commit: `f32dfe1`. Publisher implementation commit: `22df859` — `Harden Prologue print transformation`. All 11 publishing tests pass. The actual-source HTML specimen renders no editorial instructions, and its native break remains invisible. The editor independently inspected the isolated PDF and the full Volume I pages: the opening ends with “The basket was still there.” on printed page 1 (physical page 7, recto), and “That boy was me.” starts printed page 2 (physical page 8, verso). The replacement basket is legible at icon size.

The local Volume I interior and Letter proof remain 408 pages and passed geometry, recto, Open and pagination checks. Full synchronization stopped safely on seven unrelated missing Volume III SVGs; Publisher left those outside scope, staged the exact committed Prologue and basket in the ignored generated tree, and rebuilt Volume I with `--skip-sync`. This validates the Prologue in the full existing Volume I layout, not a fresh synchronization of every current manuscript. Outputs: `quarto/output/pdf/poma-volume-1-interior.pdf` and `quarto/output/pdf/poma-volume-1-home-letter.pdf`. No push, deployment or online publication occurred. The index is released to the editor for completion records.

## P-013 — New Coda III and revised closing units ready for a later authorized build

**15 November 2026 — editorial handoff record; no publishing instruction sent.** The editor adopted Fable Codas I/II and Epilogue, and added `manuscripts/volume-3/coda.md` (*The Day and the Basket*). The editorial manifest now has `v3-coda` before `epilogue` (121 main units; 122 canonical including glossary). Historical conversion records are unchanged. See [adoption notes](../closing-drafting/codas-epilogue-adoption-2026-11-15/ADOPTION_NOTES.md).

For the next author-requested publishing pass:

- Update the synchronization expected-unit count from 121 to 122 (including the glossary), plus any corresponding validation assertions. Include `content/volume-3/coda-3.qmd` after Interlude 33 and before the Epilogue in web/EPUB navigation and Volume III print order. Current `build-print.py:reading_order` includes codas only for Volumes I/II; update that deliberately.
- The new grayscale Dæg asset is `manuscripts/volume-3/assets/coda/image-01.png`. Its Markdown uses `{width=1.75in}` to keep the high-resolution file at ornament size. The current `transform_named` regex requires an image without attributes; support optional attributes or implement equivalent explicit ornament sizing before rendering the new coda. Preserve the canonical size intent.
- All four incoming units carry HTML provenance comments. Keep them in source and omit from visible output; verify named-opening and epigraph parsing with the actual new content. Keep native notes linked, including the epigraph attributions.
- Do not complete Goethe’s final stanza: Coda III quotes only its first two lines; Epilogue gives the penultimate line and deliberately omits the final one. Preserve the plane/first-light ending.
- The inherited English Rilke closing gloss remains unassigned to a translator. Resolve its provenance or obtain an author-approved fresh rendering in the final publication pass; this is not an instruction to silently rewrite it. The editorial source comment records the outstanding item.

No Quarto script/configuration or generated publication was edited here; no other chat was contacted, pushed or deployed. Existing unrelated missing Volume III assets remain outside this merge.

## P-014 — Revised Overtures II and III: later layout verification

**15 November 2026 — editorial record only; no publishing request sent.** Both canonical overtures now adopt Fable. Overture II retains the incoming page-break comment before “That man was me” and uses native `{{< pagebreak >}}`, following P-007; confirm the break in the next authorized Volume II print build. Both overtures now have leading provenance comments and note-bearing Camus epigraphs; Overture III also has a Persian-couplet source note. Check named-opening parsing and footnote handling against these actual sources. Overture III intentionally has a soft recognition: no new page break or concealment of earlier first-person cues. Existing images remain unchanged. Manuscript-level validation is recorded in the [adoption notes](../overture-drafting/overtures-ii-iii-adoption-2026-11-15/ADOPTION_NOTES.md); no Quarto infrastructure, generated content or deployment changed.

## P-015 — Front-matter reading order and two kinds of contents

**20 November 2026 — editorial placement decision recorded for the next author-requested publishing pass.** Sam delegated the placement of the comprehensive descriptive index and distinguished it from each volume’s conventional generated contents. The editorial choice is **Prologue / Overture I → Introduction → descriptive whole-book map → Volume I opening / Φ**. Keep the Prologue as the first narrative piece; the map follows the Introduction as a separate optional navigation aid. Ordinary volume contents remain in prelims. Include the descriptive whole-book map in Volume I and the combined edition; the separate volumes retain their own conventional contents.

Canonical `manuscripts/front-matter/index.md` now lists Prologue before Introduction and carries an invisible placement note. The current web/EPUB `_quarto.yml` still places content-summary and Introduction before the Prologue; `build-print.py:reading_order` currently starts the narrative with the Prologue but omits the Introduction and descriptive map. Reconcile both representations in the next authorized publishing run, preserving the Prologue’s established page-break/recto treatment. The descriptive map must not be confused with an alphabetical back-of-book index or embedded wholesale in the Introduction’s prose.

This is a layout handoff, not a claim that generated editions are already reordered. No Quarto scripts/configuration, generated content, other chat, push or deployment was touched.
