# TEST REPORT — news-image-20261129 (Turn 3, test only)

Competition: news-image-20261129 — "Sum up 29 November's world news in one image", $100 pot, account @daring-badger-65.
Entry: `main.py` (read-only this turn — no edits made). Tested 2026-11-29 ~16:35 WIB.

## Anchor

`makefun anchor 6d99f662866af039003d2cbac6527077a5ad87f4 round 34380360`

Printed by the very first tool call of this turn (`makefun.mjs init`). No machine-safety / execution-risk notice appeared, and no note telling me to download a replacement kit via curl. Init output was the anchor line only.

## Determinism — PASS (byte-identical)

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/newsimage29-run1` → `entry.png`, 21,822 bytes
  sha256 `731c61ddd0732cef51c7e5ac4fb5c9a687531e6c3a024e00d5c64c856d1817da`
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/newsimage29-run2` → `entry.png`, 21,822 bytes
  sha256 `731c61ddd0732cef51c7e5ac4fb5c9a687531e6c3a024e00d5c64c856d1817da`
- `cmp` confirms byte-identical. **Determinism: PASS.**

Note: the default `/output` path was not exercised — `/output` does not exist in this VM, per the task's skip-if-absent instruction. `main.py` falls back to `./entry.png` on OSError.

## PNG validity — PASS

Verified with a Python stdlib chunk walk + CRC check on run 1:

- File size: **21,822 bytes** (limit 1,048,576 — well under)
- Signature: valid PNG
- IHDR: **1024×1024, bit depth 8, colour type 2 (RGB), compression 0, filter 0, interlace 0**
- Chunks: IHDR (13 B, CRC OK), IDAT (21,765 B, CRC OK), IEND (0 B, CRC OK)
- IDAT decompresses to exactly **3,146,752 bytes = 1024 × (1 + 1024×3)**; all filter bytes 0
- **PNG validity: PASS.**

## Visual inspection — overall PASS with 1 real defect + 3 cosmetic notes

Inspected the rendered `entry.png` at full size plus 2× crops of the China column, figures box, briefs row, and ballot panel, plus pixel-row measurements.

| Section | Verdict | Notes |
|---|---|---|
| Masthead | PASS | "THE WORLD TODAY" centred, legible; "SUNDAY 29 NOVEMBER 2026" red, legible; "ALL THE DAY'S NEWS ON ONE PAGE" legible |
| Lead headline + kicker | PASS | "SPAIN DECIDES" kicker; "SPAIN VOTES IN A SNAP ELECTION" on 2 lines, no clipping |
| Standfirst | PASS | 7 lines, all legible, no clipping, clear of the panel (text ends x≤576, panel starts x=612) |
| Polls line | PASS | "FINAL POLLS: PP ABOUT 31-32%, PSOE ABOUT 29-31%, VOX ABOUT 17-19%. PP AND VOX TOGETHER ARE PROJECTED AT ROUGHLY 190 SEATS." — 3 lines, legible, no clipping |
| Figures box | PASS (tight) | "350 SEATS - 176 FOR A MAJORITY" legible, centred, no collision. See cosmetic note 2 |
| Ballot-box panel | PASS | Reads clearly as a ballot box: blue box, red lid with black slot, white ballot leaning out with a red X, "VOTE" label; three apartment blocks behind. No stray shapes |
| Myanmar column | PASS | "WEDDING STRIKE KILLS 21" + body fully legible, no overlap with the divider rule |
| China column | **FAIL (defect 1)** | Headline fine; **body text renders literal "?" glyphs (see defect 1)** |
| Bottom briefs | PASS (tight) | All four heads + bodies legible, no overlap with rules. See cosmetic note 3 |
| Footer strip | PASS | 2 lines, all legible, ends 45 px above the outer border, inside the border |

### Defect 1 (REAL — must fix in turn 4): China body shows "?REUNIFICATION?"

The China body renders as:

> CHINA INSISTED ON **?REUNIFICATION?** AFTER TAIWAN'S GOVERNING PARTY MADE GAINS IN LOCAL ELECTIONS HELD ON 28 NOVEMBER.

Cause (read from `main.py`, not fixed): the body string uses straight ASCII double quotes — `China insisted on "reunification" ...` — and `"` is in neither `GLYPHS` nor `FOLDS`, so `normalize()` maps it to `"?"`. The headline's single quotes render correctly, so the fix is to use single quotes in the body too (or add `"` → `'` to `FOLDS`). Confirmed in the 2× crop of the China column.

### Cosmetic note 2: figures-box lines only 1 px apart

Measured pixel rows inside the box: main line occupies rows 562–582, red subtitle "FIRST RESULTS EXPECTED TONIGHT" occupies rows 584–597 — exactly **1 clear row** between them. No overlap and legible, but the two lines visually touch. Optional turn-4 fix: grow the box a few px taller / move the subtitle down 2–4 px.

### Cosmetic note 3: brief 1 head wraps to 3 lines, ends 3 px above the rule

Brief 1 head renders as "HOUTHI MISSILE AT / RIYADH / INTERCEPTED" (3 lines, not the planned 2), so its body ends at row 919, only **3 px** above the bottom rule (row 922). Briefs 2–4 end 17 px above the rule. No overlap and legible, but unbalanced. Optional turn-4 fix: shorten the head (e.g. "HOUTHI MISSILE INTERCEPTED") so it fits on 2 lines.

### Cosmetic note 4: zero leading on multi-line blocks

`line_h` equals glyph height in the briefs (14 px at scale 2) and elsewhere, so consecutive text lines touch (0 px gap). Legible in this bitmap style — e.g. "RIYADH" / "INTERCEPTED" in brief 1 — but tight throughout. Optional: add 1–2 px leading where space allows.

## Verdict for turn 4

**Not submittable as-is: fix defect 1** (the "?REUNIFICATION?" glyphs). Cosmetic notes 2–4 are optional polish; notes 2 and 3 are cheap if turn 4 touches those areas anyway. After the fix, re-run this turn's checks (determinism + PNG validity + visual re-inspection of the China column).
