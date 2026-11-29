# REVISE — news-image-20261129 (Turn 4, revise + re-verify)

Competition: news-image-20261129 — "Sum up 29 November's world news in one image", $100 pot, account @daring-badger-65.
Entry: `main.py`. Revised 2026-11-29 ~16:45 WIB, from TEST-REPORT.md (turn 3).

## Anchor

`makefun anchor 6d99f662866af039003d2cbac6527077a5ad87f4 round 34380360`

Printed by the very first tool call of this turn (`makefun.mjs init` in `~/workspace/makefun/newsimage29`). No machine-safety / execution-risk notice appeared, and no note telling me to download a replacement kit via curl. Init output was the anchor line only.

## What was changed and why

### Fix 1 (REAL defect, from TEST-REPORT.md defect 1): China body `?REUNIFICATION?`

- **Cause:** the China body string used straight ASCII double quotes — `China insisted on "reunification" ...` — and `"` is in neither `GLYPHS` nor `FOLDS`, so `normalize()` mapped each `"` to `?`. The headline already used single quotes and rendered correctly.
- **Fix (one line, `main.py`):**
  - Before: `china = ("China insisted on \"reunification\" after Taiwan's "`
  - After: `china = ("China insisted on 'reunification' after Taiwan's "`
- No fact, number, or wording changed — only the quote characters.
- **Sweep for the same defect:** every rendered string in `main.py` (masthead, lead, standfirst, polls, figures box, Myanmar column, China column, all four briefs, footer, "VOTE") was run through `normalize()` and checked for an introduced `?`. The China body was the ONLY string that introduced one. After the fix, zero rendered strings introduce `?`. Remaining `"` characters in the source: 0 (checked with `src.count('\\"')` → 0).

### Fix 2 (cosmetic, TEST-REPORT.md note 3): brief 1 head wrapped to 3 lines

- **Fix (one line, `main.py`):**
  - Before: `("HOUTHI MISSILE AT RIYADH INTERCEPTED",`
  - After: `("HOUTHI MISSILE AT RIYADH DOWNED",`
- Fact identical (missile was intercepted = downed); the head now wraps to 2 lines ("HOUTHI MISSILE AT / RIYADH DOWNED"), matching briefs 2–4. Figures box and line heights untouched, per the task.

Cosmetic notes 2 (figures-box 1 px gap) and 4 (zero leading) were left as-is — legible, no overlap, and not in this turn's scope.

## Re-verification

### Determinism — PASS (byte-identical)

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/newsimage29-r1` → `entry.png`, 21,717 bytes
  sha256 `f230661e0e72d89ab2b02e33d06a2999a6101c6d153fcd16eabdd94a12271a16`
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/newsimage29-r2` → `entry.png`, 21,717 bytes
  sha256 `f230661e0e72d89ab2b02e33d06a2999a6101c6d153fcd16eabdd94a12271a16`
- `cmp` confirms byte-identical. **Determinism: PASS.**
- Previous hash (turn 3, pre-fix) was `731c61ddd0732cef51c7e5ac4fb5c9a687531e6c3a024e00d5c64c856d1817da` (21,822 bytes) — the hash changed as expected from the two text edits.

### PNG validity — PASS

- File size: **21,717 bytes** (limit 1,048,576 — well under)
- Signature: valid PNG; IHDR: **1024×1024, bit depth 8, colour type 2 (RGB), compression 0, filter 0, interlace 0**; all chunk CRCs OK.

### Visual re-check — PASS

Read the rendered `entry.png` at full size plus 2× crops of the China column and the briefs row.

- **China column — FIXED:** body now reads `CHINA INSISTED ON 'REUNIFICATION' AFTER TAIWAN'S GOVERNING PARTY MADE GAINS IN LOCAL ELECTIONS HELD ON 28 NOVEMBER.` with single quotes; no `?` glyphs anywhere in the column. Headline still `CHINA INSISTS ON 'REUNIFICATION'`.
- **Brief 1 — FIXED:** head now 2 lines (`HOUTHI MISSILE AT / RIYADH DOWNED`); body `SAUDI DEFENCES INTERCEPTED IT.` sits clear of the bottom rule.
- **No regressions:** masthead ("THE WORLD TODAY", "SUNDAY 29 NOVEMBER 2026"), lead ("SPAIN VOTES IN A SNAP ELECTION"), standfirst, polls line, figures box ("350 SEATS - 176 FOR A MAJORITY" / "FIRST RESULTS EXPECTED TONIGHT"), ballot-box panel, Myanmar column, briefs 2–4, and footer strip all still legible, no clipping or overlap.

## Verdict for turn 5

**Submittable.** Defect 1 fixed and visually confirmed; determinism and PNG validity pass; no regressions observed. Not committed (turn 5's job).
