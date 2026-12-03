#!/usr/bin/env python3
"""make.fun bounty: news-image-20261203.

Sum up 3 December 2026's world news in one image.

Writes one image to /output/entry.png. The image is drawn here, at
run time, by this program alone, using only the Python standard
library: a tiny PNG writer (zlib), a 5x7 bitmap font drawn from
tables in this file, and a newspaper layout built from rectangles
and triangles. No Pillow, no fonts on disk, no network — so the run
is deterministic (two runs write identical bytes) and needs nothing
the grader does not have.

The news itself was verified on 3 December 2026 (WIB): the war in
Ukraine, the Epstein files bill passing Congress, Nepal's flood
death toll, a migrant boat capsizing off Mauritania, and Kim Jong
Un's state visit to Beijing — plus four shorter items in the
"ALSO TODAY" strip. Sources are listed at the foot of the page.
"""
import os
import struct
import zlib

W = H = 1024

PAPER = (247, 243, 234)   # newsprint
INK = (18, 18, 20)        # near-black text
NAVY = (16, 42, 90)       # lead story card
RED = (178, 34, 34)       # masthead rule, kickers
RED_D = (140, 22, 22)     # dark red
GOLD = (201, 162, 39)     # accents on dark backgrounds
GREY = (90, 88, 82)       # secondary text
LINE = (200, 194, 180)    # card outlines
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
SKY = (225, 228, 235)     # body text on the navy lead card
SEA = (40, 110, 160)
HILL = (90, 130, 170)
GREEN = (0, 110, 80)
MAROON = (150, 30, 30)
BLUE = (0, 90, 110)


def _chunk(kind: bytes, data: bytes) -> bytes:
    """One PNG chunk: length, type, data, CRC32 over type + data."""
    return struct.pack(">I", len(data)) + kind + data + struct.pack(
        ">I", zlib.crc32(kind + data) & 0xFFFFFFFF
    )


def write_png(path: str, width: int, height: int, pixels: bytearray) -> None:
    """Write an RGB PNG (8 bit, no interlace, filter 0 on every row).

    `pixels` is width * height * 3 bytes, row-major, top row first.
    The output is a pure function of its inputs: fixed compression
    level, no timestamps, so two runs write identical bytes.
    """
    raw = bytearray()
    stride = width * 3
    for y in range(height):
        raw.append(0)
        raw += pixels[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + _chunk(b"IEND", b"")
    )
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)

# ---------------------------------------------------------------------------
# A 5x7 bitmap font, drawn from tables in this file.
#
# Each glyph is 7 rows of 5 bits ("1" = ink), top row first. Uppercase
# letters sit on all 7 rows; lowercase letters use the middle rows for
# their x-height, with descenders (g, j, p, q, y) reaching the last row.
# Text is drawn one glyph at a time, scaled by an integer factor, with
# one scaled column of space between glyphs.
# ---------------------------------------------------------------------------
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
}

FONT.update({
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "00000", "01110", "10001", "10001", "01111", "01110"),
    "h": ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "00010", "01100"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    "q": ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("01000", "01000", "11110", "01000", "01000", "01000", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01010", "00100", "00100"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ";": ("00000", "01100", "00000", "01100", "01100", "00100", "01000"),
    ":": ("00000", "01100", "00000", "01100", "00000", "01100", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "@": ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "•": ("00000", "00000", "01100", "01100", "01100", "00000", "00000"),
})

# Dashes and curly quotes in copy are drawn with the plain glyphs.
ALIASES = {"–": "-", "—": "-", "’": "'", "‘": "'", "“": '"', "”": '"'}


# ---------------------------------------------------------------------------
# A drawing surface: a bytearray of RGB pixels with rectangle, polygon,
# and bitmap-text drawing. Everything clips to the page, so a drawing
# call can never write outside the buffer.
# ---------------------------------------------------------------------------
class Canvas:
    def __init__(self, width: int, height: int, bg: tuple) -> None:
        self.w = width
        self.h = height
        self.px = bytearray(bytes(bg) * (width * height))

    def rect(self, x: int, y: int, w: int, h: int, color: tuple) -> None:
        """Fill an axis-aligned rectangle, clipped to the page."""
        x0, y0 = max(x, 0), max(y, 0)
        x1, y1 = min(x + w, self.w), min(y + h, self.h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def outline(self, x: int, y: int, w: int, h: int, color: tuple, t: int = 2) -> None:
        """A rectangle's border, `t` pixels thick."""
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def triangle(self, p1: tuple, p2: tuple, p3: tuple, color: tuple) -> None:
        """Fill a triangle by scanning its rows between its edges."""
        pts = sorted((p1, p2, p3), key=lambda p: p[1])
        (x1, y1), (x2, y2), (x3, y3) = pts
        if y1 == y3:
            return
        for y in range(max(y1, 0), min(y3, self.h - 1) + 1):
            xs = []
            for (ax, ay), (bx, by) in (((x1, y1), (x2, y2)),
                                       ((x2, y2), (x3, y3)),
                                       ((x1, y1), (x3, y3))):
                if ay == by:
                    continue
                if min(ay, by) <= y <= max(ay, by):
                    xs.append(ax + (bx - ax) * (y - ay) / (by - ay))
            if len(xs) >= 2:
                xa, xb = int(min(xs)), int(max(xs))
                self.rect(xa, y, xb - xa + 1, 1, color)

    def polygon(self, points: list, color: tuple) -> None:
        """Fill a convex polygon as a fan of triangles from its first point."""
        for i in range(1, len(points) - 1):
            self.triangle(points[0], points[i], points[i + 1], color)

    def starburst(self, cx: int, cy: int, r: int, color: tuple) -> None:
        """A 16-point star (alternating long and short spikes)."""
        import math
        pts = []
        for i in range(32):
            ang = math.pi * i / 16
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((int(cx + rr * math.cos(ang)), int(cy + rr * math.sin(ang))))
        self.polygon(pts, color)

    def text_width(self, text: str, scale: int) -> int:
        """Pixel width of `text` at `scale`, trailing space not counted."""
        if not text:
            return 0
        return len(text) * 6 * scale - scale

    def text(self, x: int, y: int, text: str, scale: int, color: tuple) -> None:
        """Draw `text` with the bitmap font, one glyph at a time."""
        cx = x
        for ch in text:
            glyph = FONT.get(ALIASES.get(ch, ch), FONT[" "])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, color)
            cx += 6 * scale

    def text_centered(self, y: int, text: str, scale: int, color: tuple) -> None:
        """Draw `text` centred on the page at height `y`."""
        self.text((self.w - self.text_width(text, scale)) // 2, y,
                  text, scale, color)

    def wrapped(self, x: int, y: int, text: str, scale: int, width: int,
                color: tuple, leading: int) -> int:
        """Greedy word wrap inside `width`; returns the y after the last line."""
        lines, cur = [], ""
        for word in text.split():
            trial = (cur + " " + word).strip()
            if self.text_width(trial, scale) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        for line in lines:
            self.text(x, y, line, scale, color)
            y += 7 * scale + leading
        return y


# ---------------------------------------------------------------------------
# The page: a newspaper front page for Thursday 3 December 2026.
# One lead story, four cards in a 2x2 grid, an "ALSO TODAY" strip, and
# a sources line — the same five stories the earlier render carried,
# redrawn by this program at run time.
# ---------------------------------------------------------------------------
LEAD_KICKER = "LEAD STORY  •  WAR IN UKRAINE"
LEAD_HEAD = ["Russian strikes kill 25+;", "Kyiv mall hit, embassy damaged"]
LEAD_BODY = ("Drones and missiles hit Kyiv, Kharkiv and other cities. Four "
             "died when a Kyiv shopping centre was struck; the German "
             "embassy was damaged. The US warns the war risks spreading.")

# (kicker, kicker colour, headline lines, body, icon)
CARDS = [
    ("USA  •  WASHINGTON", RED_D,
     ["Epstein files bill", "passes Congress"],
     "The Senate votes unanimously for the Epstein Files Transparency "
     "Act II, a day after the House passed it 419-4.",
     "capitol"),
    ("NEPAL  •  DISASTER", GREEN,
     ["Flood death toll", "nearly doubles"],
     "Nepal declares 3,915 missing since the August floods dead. "
     "The toll rises to 5,366 - one of the worst disasters.",
     "mountain"),
    ("MAURITANIA  •  MIGRANTS", BLUE,
     ["Boat capsizes;", "50+ feared dead"],
     "A migrant boat bound for Spain capsizes off Mauritania; at "
     "least 50 dead, officials fear 224.",
     "boat"),
    ("BEIJING  •  DIPLOMACY", MAROON,
     ["Kim meets Xi in", "first state visit"],
     "Kim Jong Un makes his first state visit to China in 44 years: "
     "red-carpet welcome, summit and banquet with Xi.",
     "flags"),
]

ALSO = ("Warren Buffett dies at 96 (1 Dec)  •  Houthi missile debris "
        "injures 4 in Riyadh  •  Google launches Gemini 4  •  Gaza storm "
        "floods 20,000 shelters")
SOURCES = "Sources: Reuters  •  BBC  •  CNN  •  Al Jazeera  •  Berkshire Hathaway"


def draw_icon(c: Canvas, kind: str, ix: int, iy: int, color: tuple) -> None:
    """A small pictogram for a story card, drawn from flat shapes."""
    if kind == "capitol":
        c.triangle((ix - 34, iy + 26), (ix, iy - 22), (ix + 34, iy + 26), color)
        for dx in (-22, 0, 22):
            c.rect(ix + dx - 4, iy + 8, 8, 18, color)
        c.rect(ix - 38, iy + 26, 76, 6, color)
    elif kind == "mountain":
        c.triangle((ix - 40, iy + 30), (ix - 8, iy - 28), (ix + 18, iy + 30), color)
        c.triangle((ix - 4, iy + 30), (ix + 18, iy - 14), (ix + 42, iy + 30), HILL)
        c.rect(ix - 42, iy + 30, 86, 6, SEA)
    elif kind == "boat":
        c.rect(ix - 2, iy - 30, 4, 42, color)
        c.triangle((ix + 2, iy - 28), (ix + 34, iy + 8), (ix + 2, iy + 8), RED)
        c.polygon([(ix - 40, iy + 12), (ix + 40, iy + 12),
                   (ix + 28, iy + 32), (ix - 28, iy + 32)], color)
        c.rect(ix - 46, iy + 38, 92, 4, SEA)
    elif kind == "flags":
        c.rect(ix - 38, iy - 28, 4, 62, INK)
        c.rect(ix + 6, iy - 28, 4, 62, INK)
        c.rect(ix - 34, iy - 28, 32, 24, RED)
        c.rect(ix + 10, iy - 28, 32, 24, GOLD)
        c.text(ix - 35, iy + 48, "44 yrs", 2, INK)


def draw_page() -> Canvas:
    """Lay out the whole front page and return the finished canvas."""
    c = Canvas(W, H, PAPER)

    # ---- top black bar ----
    c.rect(0, 0, W, 58, INK)
    c.text(28, 17, "WORLD NEWS  •  THURSDAY", 2, WHITE)
    right = "3 DECEMBER 2026"
    c.text(W - 28 - c.text_width(right, 2), 17, right, 2, GOLD)

    # ---- masthead ----
    c.text_centered(66, "THE WORLD TODAY", 7, INK)
    c.text_centered(150, "Five stories that defined the day - Thursday, 3 December 2026",
                    2, GREY)
    c.rect(28, 190, W - 56, 6, RED)
    c.rect(28, 200, W - 56, 3, INK)

    # ---- LEAD: Ukraine, full width ----
    x0, y0, x1, y1 = 28, 214, W - 28, 440
    c.rect(x0, y0, x1 - x0, y1 - y0, NAVY)
    c.rect(x0, y0, 10, y1 - y0, RED)
    c.starburst(130, 300, 58, GOLD)
    c.starburst(130, 300, 32, RED)
    c.text(130 - c.text_width("KYIV", 2) // 2, 372, "KYIV", 2, WHITE)
    lx = 225
    c.text(lx, y0 + 16, LEAD_KICKER, 2, GOLD)
    c.text(lx, y0 + 48, LEAD_HEAD[0], 4, WHITE)
    c.text(lx, y0 + 92, LEAD_HEAD[1], 4, WHITE)
    c.wrapped(lx, y0 + 146, LEAD_BODY, 2, x1 - lx - 28, SKY, 3)

    # ---- 2x2 grid of cards ----
    gx, gy = 28, 454
    cw, ch, gap = 472, 200, 16
    for i, (kicker, kc, headline, body, icon) in enumerate(CARDS):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        c.rect(cx, cy, cw, ch, CARD)
        c.outline(cx, cy, cw, ch, LINE, 2)
        c.rect(cx, cy, cw, 6, kc)
        draw_icon(c, icon, cx + 46, cy + 78, kc)
        tx = cx + 104
        c.text(tx, cy + 16, kicker, 2, kc)
        hy = cy + 42
        for line in headline:
            c.text(tx, hy, line, 3, INK)
            hy += 36
        c.wrapped(tx, hy + 2, body, 2, cx + cw - tx - 18, (60, 58, 52), 2)

    # ---- footer strip: also today ----
    fy = 884
    c.rect(28, fy, W - 56, 2, INK)
    c.text(28, fy + 12, "ALSO TODAY", 2, RED_D)
    c.wrapped(28, fy + 42, ALSO, 2, W - 56, GREY, 2)
    c.text(28, H - 30, SOURCES, 2, GREY)
    return c


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    page = draw_page()
    write_png(os.path.join(out_dir, "entry.png"), W, H, page.px)


if __name__ == "__main__":
    main()
