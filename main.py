#!/usr/bin/env python3
"""THE WORLD TODAY - Sunday 29 November 2026 newspaper front page.

A single deterministic 1024x1024 PNG drawn with the Python standard
library only: a hand-rolled PNG encoder and a hand-authored 5x7 bitmap
font. No network at runtime, no clock, no randomness; the same input
always produces the same bytes.

Lead: Spain votes in a snap general election. Also inside: the Myanmar
wedding strike, China on Taiwan, and the day's briefs.
"""
import math
import os
import struct
import sys
import zlib

W = 1024
H = 1024

# ------------------------------------------------------------ palette
PAPER = (246, 241, 226)       # newsprint cream
PAPER_DARK = (232, 224, 198)  # shaded panel fill
INK = (22, 22, 22)            # headline black
GREY = (96, 96, 88)           # secondary text
LIGHT = (214, 206, 182)       # hairline rules
RED = (178, 32, 32)           # kickers and accents
WHITE = (255, 255, 255)
BLUE = (52, 84, 118)          # ballot box / buildings
BRICK = (172, 112, 88)        # apartment block
STONE = (150, 148, 138)       # apartment block

# ------------------------------------------------------------ 5x7 font
# One entry per printable character: seven rows of five cells, where
# '#' is an inked cell and '.' is blank. All text is rendered in
# capitals through NORMALIZE below.
GLYPHS = {
    "A": (" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"),
    "B": ("#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "),
    "C": (" ### ", "#   #", "#    ", "#    ", "#    ", "#   #", " ### "),
    "D": ("#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "),
    "E": ("#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"),
    "F": ("#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "),
    "G": (" ### ", "#   #", "#    ", "# ###", "#   #", "#   #", " ####"),
    "H": ("#   #", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"),
    "I": (" ### ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "),
    "J": ("  ###", "   # ", "   # ", "   # ", "   # ", "#  # ", " ##  "),
    "K": ("#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"),
    "L": ("#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"),
    "M": ("#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"),
    "N": ("#   #", "##  #", "# # #", "#  ##", "#   #", "#   #", "#   #"),
    "O": (" ### ", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "),
    "P": ("#### ", "#   #", "#   #", "#### ", "#    ", "#    ", "#    "),
    "Q": (" ### ", "#   #", "#   #", "#   #", "# # #", "#  # ", " ## #"),
    "R": ("#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"),
    "S": (" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "),
    "T": ("#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  "),
    "U": ("#   #", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "),
    "V": ("#   #", "#   #", "#   #", "#   #", "#   #", " # # ", "  #  "),
    "W": ("#   #", "#   #", "#   #", "# # #", "# # #", "# # #", " # # "),
    "X": ("#   #", " # # ", "  #  ", "  #  ", "  #  ", " # # ", "#   #"),
    "Y": ("#   #", "#   #", " # # ", "  #  ", "  #  ", "  #  ", "  #  "),
    "Z": ("#####", "    #", "   # ", "  #  ", " #   ", "#    ", "#####"),
    "0": (" ### ", "#  ##", "# # #", "# # #", "##  #", "#   #", " ### "),
    "1": ("  #  ", " ##  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "),
    "2": (" ### ", "#   #", "    #", "   # ", "  #  ", " #   ", "#####"),
    "3": ("#####", "   # ", "  #  ", "   # ", "    #", "#   #", " ### "),
    "4": ("   # ", "  ## ", " # # ", "#   #", "#####", "   # ", "   # "),
    "5": ("#####", "#    ", "#### ", "    #", "    #", "#   #", " ### "),
    "6": (" ##  ", " #   ", "#    ", "#### ", "#   #", "#   #", " ### "),
    "7": ("#####", "    #", "   # ", "  #  ", " #   ", " #   ", " #   "),
    "8": (" ### ", "#   #", "#   #", " ### ", "#   #", "#   #", " ### "),
    "9": (" ### ", "#   #", "#   #", " ####", "    #", "   # ", " ##  "),
    ".": ("     ", "     ", "     ", "     ", "     ", " ##  ", " ##  "),
    ",": ("     ", "     ", "     ", "     ", " ##  ", " ##  ", " #   "),
    "'": (" ##  ", " ##  ", " #   ", "     ", "     ", "     ", "     "),
    "-": ("     ", "     ", "     ", "#####", "     ", "     ", "     "),
    ":": ("     ", " ##  ", " ##  ", "     ", " ##  ", " ##  ", "     "),
    ";": ("     ", " ##  ", " ##  ", "     ", " ##  ", " #   ", "#    "),
    "!": ("  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "     ", "  #  "),
    "?": (" ### ", "#   #", "    #", "   # ", "  #  ", "     ", "  #  "),
    "%": ("##  #", "## # ", "    #", "   # ", "  #  ", " # ##", "#  ##"),
    "+": ("     ", "  #  ", "  #  ", " ### ", "  #  ", "  #  ", "     "),
    "/": ("    #", "    #", "   # ", "  #  ", " #   ", "#    ", "#    "),
    "(": ("   ##", "  #  ", " #   ", " #   ", " #   ", "  #  ", "   ##"),
    ")": ("##   ", "  #  ", "   # ", "   # ", "   # ", "  #  ", "##   "),
    "$": ("  #  ", " ####", "# #  ", " ### ", "  # #", "#### ", "  #  "),
    "&": (" ##  ", "#  # ", "# #  ", " #   ", "# # #", "#  # ", " # # "),
    " ": ("     ", "     ", "     ", "     ", "     ", "     ", "     "),
    "\u2022": ("     ", "     ", " ##  ", " ##  ", "     ", "     ", "     "),
}

# Fold accented / curly characters onto plain ASCII before rendering.
FOLDS = {
    "\u00c1": "A", "\u00c0": "A", "\u00c9": "E", "\u00cd": "I",
    "\u00d3": "O", "\u00da": "U", "\u00d1": "N", "\u00e1": "A",
    "\u00e9": "E", "\u00ed": "I", "\u00f3": "O", "\u00fa": "U",
    "\u00f1": "N", "\u2019": "'", "\u2018": "'", "\u201c": "'",
    "\u201d": "'", "\u2013": "-", "\u2014": "-",
}


def normalize(text):
    out = []
    for ch in text.upper():
        if ch in FOLDS:
            out.append(FOLDS[ch])
        elif ch in GLYPHS:
            out.append(ch)
        else:
            out.append("?")
    return "".join(out)


def advance(ch, scale):
    # Commas tuck against the preceding digit ("31-32%", not "31 -32%").
    return 4 * scale if ch == "," else 6 * scale


def text_width(text, scale, bold=False):
    text = normalize(text)
    if not text:
        return 0
    w = sum(advance(ch, scale) for ch in text) - scale
    return w + len(text) if bold else w


# -------------------------------------------------------------- canvas
PIX = bytearray(W * H * 3)


def set_px(x, y, colour):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        PIX[i], PIX[i + 1], PIX[i + 2] = colour


def fill_rect(x, y, w, h, colour):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            PIX[i], PIX[i + 1], PIX[i + 2] = colour


def outline_rect(x, y, w, h, colour, thick=2):
    fill_rect(x, y, w, thick, colour)
    fill_rect(x, y + h - thick, w, thick, colour)
    fill_rect(x, y, thick, h, colour)
    fill_rect(x + w - thick, y, thick, h, colour)


def hline(x, y, w, colour, thick=2):
    fill_rect(x, y, w, thick, colour)


def vline(x, y, h, colour, thick=2):
    fill_rect(x, y, thick, h, colour)


def fill_circle(cx, cy, r, colour):
    for yy in range(cy - r, cy + r + 1):
        dx = int(math.sqrt(max(0, r * r - (yy - cy) ** 2)))
        fill_rect(cx - dx, yy, dx * 2 + 1, 1, colour)


def draw_line(x0, y0, x1, y1, colour, thick=2):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        fill_rect(x - thick // 2, y - thick // 2, thick, thick, colour)


def point_in_poly(x, y, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y):
            if x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                inside = not inside
        j = i
    return inside


def fill_poly(poly, colour):
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    for yy in range(min(ys), max(ys) + 1):
        for xx in range(min(xs), max(xs) + 1):
            if point_in_poly(xx, yy, poly):
                set_px(xx, yy, colour)


def draw_text(x, y, text, scale, colour, bold=False):
    text = normalize(text)
    cx = x
    for ch in text:
        glyph = GLYPHS.get(ch, GLYPHS["?"])
        for row in range(7):
            for col in range(5):
                if glyph[row][col] == "#":
                    fill_rect(cx + col * scale, y + row * scale,
                              scale, scale, colour)
                    if bold:
                        fill_rect(cx + col * scale + 1, y + row * scale,
                                  scale, scale, colour)
        cx += advance(ch, scale)
    return cx


def draw_centered(y, text, scale, colour, bold=False):
    w = text_width(text, scale, bold)
    draw_text((W - w) // 2, y, text, scale, colour, bold)
    return y + 7 * scale


def wrap(text, scale, max_w, bold=False):
    words = normalize(text).split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale, bold) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(x, y, text, scale, colour, max_w, line_h, bold=False):
    for line in wrap(text, scale, max_w, bold):
        draw_text(x, y, line, scale, colour, bold)
        y += line_h
    return y


# --------------------------------------------------------- illustration
def draw_spain_panel(x, y, w, h):
    """Ballot box with a ballot paper, apartment blocks behind it.

    The blocks nod to the campaign's housing theme; the box is the
    election itself. Everything stays inside the panel border.
    """
    fill_rect(x, y, w, h, PAPER_DARK)
    outline_rect(x, y, w, h, INK, 3)
    ground_y = y + 152

    # Three apartment blocks, left to right.
    blocks = [
        (x + 12, y + 18, 110, 134, STONE),
        (x + 130, y + 8, 110, 144, BLUE),
        (x + 248, y + 24, 110, 128, BRICK),
    ]
    for bx, by, bw, bh, colour in blocks:
        fill_rect(bx, by, bw, bh, colour)
        outline_rect(bx, by, bw, bh, INK, 2)
        # Window grid: 4 columns x 5 rows of lit windows.
        for r in range(5):
            for c in range(4):
                fill_rect(bx + 10 + c * 26, by + 10 + r * 24,
                          14, 16, PAPER)

    # Pavement strip the box stands on.
    fill_rect(x + 3, ground_y, w - 6, h - (ground_y - y) - 3, LIGHT)
    hline(x + 3, ground_y, w - 6, INK, 2)

    # Ballot paper rising out of the slot, leaning right.
    bx = x + (w - 150) // 2
    paper = [(bx + 55, y + 133), (bx + 100, y + 133),
             (bx + 118, y + 78), (bx + 73, y + 78)]
    fill_poly(paper, WHITE)
    for i in range(len(paper)):
        x0, y0 = paper[i]
        x1, y1 = paper[(i + 1) % len(paper)]
        draw_line(x0, y0, x1, y1, INK, 2)
    # A cross marked on the paper, plus a ruled line beneath it.
    draw_line(bx + 78, y + 92, bx + 98, y + 112, RED, 3)
    draw_line(bx + 98, y + 92, bx + 78, y + 112, RED, 3)
    draw_line(bx + 76, y + 122, bx + 100, y + 122, GREY, 2)

    # Ballot box: body, lid, slot, and a VOTE label.
    by = y + 141
    fill_rect(bx, by, 150, 70, BLUE)
    outline_rect(bx, by, 150, 70, INK, 3)
    fill_rect(bx - 5, y + 131, 160, 14, RED)
    outline_rect(bx - 5, y + 131, 160, 14, INK, 2)
    # Ballot slot: a wide black opening across the lid, with the paper
    # rising out of its middle.
    fill_rect(bx + 38, y + 135, 74, 5, INK)
    label = "VOTE"
    lw = text_width(label, 2, True)
    draw_text(bx + (150 - lw) // 2, by + 28, label, 2, WHITE, True)


# ---------------------------------------------------------------- page
def build():
    fill_rect(0, 0, W, H, PAPER)
    outline_rect(14, 14, W - 28, H - 28, INK, 3)
    margin = 36
    inner_w = W - margin * 2

    # Masthead.
    hline(margin, 26, inner_w, INK, 4)
    hline(margin, 34, inner_w, INK, 1)
    draw_centered(42, "THE WORLD TODAY", 9, INK, True)
    draw_centered(110, "SUNDAY 29 NOVEMBER 2026", 4, RED, True)
    draw_centered(142, "ALL THE DAY'S NEWS ON ONE PAGE", 2, GREY)
    hline(margin, 162, inner_w, INK, 4)
    hline(margin, 170, inner_w, INK, 1)

    # ---- LEAD: Spain votes.
    y = 182
    draw_text(margin, y, "SPAIN DECIDES", 3, RED, True)
    y += 26
    y = draw_wrapped(margin, y, "SPAIN VOTES IN A SNAP ELECTION",
                     6, INK, inner_w, 48, True)
    y += 8
    hline(margin, y, 180, RED, 4)
    y += 12
    standfirst = ("More than 38 million Spaniards vote today in a snap "
                  "general election. All 350 Congress seats are at stake, "
                  "176 needed for a majority. Polls open 09:00-20:00; "
                  "first results expected tonight.")
    draw_wrapped(margin, y, standfirst, 3, INK, 540, 24)
    draw_spain_panel(612, y, 376, 219)
    # Caption under the ballot panel: Spaniards vote today, polls
    # close at 20:00 (same facts as the standfirst, in one line).
    panel_caption = "SPANIARDS VOTE TODAY - POLLS CLOSE 20:00"
    cap_w = text_width(panel_caption, 1)
    draw_text(612 + (376 - cap_w) // 2, y + 223, panel_caption, 1, INK)
    y += 174
    polls = ("Final polls: PP about 31-32%, PSOE about 29-31%, Vox about "
             "17-19%. PP and Vox together are projected at roughly "
             "190 seats.")
    y = draw_wrapped(margin, y, polls, 2, INK, 540, 15)
    # Figures box: the box is taller now so the red subtitle sits a
    # clear gap below the main line instead of touching it.
    y += 20
    outline_rect(margin, y, inner_w, 60, RED, 3)
    fill_rect(margin + 3, y + 3, inner_w - 6, 54, PAPER_DARK)
    draw_centered(y + 7, "350 SEATS - 176 FOR A MAJORITY", 3, INK, True)
    draw_centered(y + 35, "FIRST RESULTS EXPECTED TONIGHT", 2, RED, True)
    y += 72
    hline(margin, y, inner_w, INK, 3)
    y += 12

    # ---- Two secondary columns.
    col_w = 456
    right_x = margin + col_w + 40
    vline(margin + col_w + 18, y, 200, LIGHT, 3)
    top = y
    # Left: Myanmar wedding strike.
    cy = top
    draw_text(margin, cy, "MYANMAR", 2, RED, True)
    cy += 20
    cy = draw_wrapped(margin, cy, "WEDDING STRIKE KILLS 21",
                      4, INK, col_w, 30, True)
    cy += 6
    myanmar = ("Airstrikes hit a wedding venue in Moe Bye district on "
               "Saturday, killing 21 people including five children, "
               "with more than 40 wounded. A market in Mrauk-U was also "
               "hit, killing nine. At least 30 killed in three strikes "
               "in all.")
    draw_wrapped(margin, cy, myanmar, 2, INK, col_w, 15)
    # Right: China on Taiwan.
    cy = top
    draw_text(right_x, cy, "CHINA - TAIWAN", 2, RED, True)
    cy += 20
    cy = draw_wrapped(right_x, cy, "CHINA INSISTS ON 'REUNIFICATION'",
                      4, INK, col_w, 30, True)
    cy += 6
    china = ("China insisted on 'reunification' after Taiwan's "
             "governing party made gains in local elections held on "
             "28 November.")
    draw_wrapped(right_x, cy, china, 2, INK, col_w, 15)
    y = top + 203
    hline(margin, y, inner_w, INK, 3)
    y += 12

    # ---- Bottom briefs: four columns.
    briefs = [
        ("HOUTHI MISSILE AT RIYADH DOWNED",
         "Saudi defences intercepted it."),
        ("EISENKOT OFFERED FIRST TURN AS PM",
         "Unity talks under way."),
        ("MSF SUSPENDS GAZA CLINIC",
         "Two MSF staff killed on 28 Nov."),
        ("VICTORIA COALITION WIN",
         "ABC projects the win in Victoria."),
    ]
    bw = 222
    gap = 21
    for i, (head, body) in enumerate(briefs):
        bx = margin + i * (bw + gap)
        if i:
            vline(bx - 11, y, 64, LIGHT, 2)
        by = draw_wrapped(bx, y, head, 2, INK, bw, 14, True)
        by += 4
        draw_wrapped(bx, by, body, 2, GREY, bw, 14)
    y += 76
    hline(margin, y, inner_w, INK, 3)
    y += 12

    # ---- Footer strip.
    footer = ("HONDURAS BUS CRASH KILLS AT LEAST 9 \u2022 ALGERIA "
              "COUNTS VOTES \u2022 MIKE LOVE DIES AT 85 \u2022 "
              "CALIFORNIA QUAKE MAGNITUDE 5 \u2022 NINE UKRAINIAN "
              "CHILDREN HOME")
    draw_wrapped(margin, y, footer, 2, INK, inner_w, 15, True)


# ----------------------------------------------------------------- png
def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def write_png(path):
    raw = bytearray()
    row_bytes = W * 3
    for yy in range(H):
        raw.append(0)
        start = yy * row_bytes
        raw.extend(PIX[start:start + row_bytes])
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.png")
        size = write_png(path)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.png")
        size = write_png(path)
    print("wrote %s (%d bytes)" % (path, size))
    if size > 1024 * 1024:
        print("ERROR: entry exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
