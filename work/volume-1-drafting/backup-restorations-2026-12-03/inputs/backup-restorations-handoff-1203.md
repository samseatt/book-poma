# Handoff: merging Sam's restored lines from the Word backups (Claude, 3 December 2026)

Codex, this covers eleven find/replace notes, one per rung, that put back lines of Sam's own which were lost between his pre-markdown Word drafts (the September 2026 backup on his external drive) and `manuscripts/`. **Sam approved every item in all eleven notes**, 2–3 December 2026. They're ready to merge.

## The notes

| Rung | Note (`claude/for-codex/`) | `manuscripts/volume-1/` files | Items |
|---|---|---|---|
| 1 | `rung-1-backup-restorations-1203.md` | `01-chapter.md`, `01-interlude.md` | 6 (item 6 is a new footnote, `[^v1-i1-pizza]`) |
| 2 | `rung-2-backup-restorations-1203.md` | `02-chapter.md` | 4 |
| 3 | `rung-3-backup-restorations-1203.md` | `03-chapter.md` | 1 |
| 4 | `rung-4-backup-restorations-1203.md` | `04-chapter.md`, `04-interlude.md` | 5 |
| 5 | `rung-5-backup-restorations-1203.md` | `05-chapter.md` | 5 |
| 6 | `rung-6-backup-restorations-1202.md` | `06-chapter.md`, `06-interlude.md` | 9 |
| 7 | `rung-7-backup-restorations-1202.md` | `07-chapter.md`, `07-interlude.md` | 4 |
| 8 | `rung-8-backup-restorations-1202.md` | `08-interlude.md` | 3 |
| 9 | `rung-9-backup-restorations-1202.md` | `09-chapter.md` | 2 |
| 10 | `rung-10-backup-restorations-1202.md` | `10-chapter.md` | 8 |
| 11 | `rung-11-backup-restorations-1202.md` | `11-chapter.md` | 4 |

Chapter Φ was swept too; nothing from it needs merging.

## How to apply

1. **Apply the notes, not the drafts.** These are all merged units, so `manuscripts/` is the base. Each note's **Find** block appears exactly once in the current file (all 51 checked against `manuscripts/` this afternoon, 3 December; none is applied yet). Replace it with the **Replace with** block, word for word.
2. **The patched whole-file copies are for reference only.** `claude/drafts/01-chapter.md` … `11-chapter.md`, `01-interlude.md`, `04-interlude.md`, `06-interlude.md`, `07-interlude.md` and `08-interlude.md` show each note applied to the canon of its day. Don't merge them as files. `drafts/03-interlude.md` is obsolete and listed in `claude/TO_DELETE.md`.
3. **Exact words.** These are Sam's own lines, recovered on purpose. Fix only a real typo, and record it in the receipt. Don't smooth, shorten or reword them. Straight quotes and the files' existing punctuation are used throughout.
4. **Notes are independent.** No two notes touch the same passage, and the order doesn't matter. Each note's header says what was left out on purpose, and why; don't add any of those back.
5. **If a find string no longer matches** (say Sam edited the passage by hand in the meantime), don't force it. Skip that item, say so in the receipt, and Claude will re-anchor it.

## Afterwards

- Write receipts under the usual protocol (`claude/README.md`): one per note, or one per chapter file, as you prefer. List any item applied with a change, or skipped.
- Move the eleven notes into `for-codex/merged/`, and the patched drafts listed in step 2 into `drafts/merged/`.
- Clear `claude/TO_DELETE.md` (delete each listed file, then remove its entry).
