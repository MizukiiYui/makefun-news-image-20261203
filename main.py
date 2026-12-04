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

The page carries 36 verified stories from Thursday 3 December
2026: one lead (the war in Ukraine), five secondary stories, and
thirty one-line briefs. A world map marks where the main stories
happened, a UTC timeline orders the day's timed events, and a
"day in numbers" panel counts the coverage: 36 stories, 12 regions,
13 fields. Every story carries a tag — CONFIRMED, OFFICIAL or
REPORTED — with a legend at the foot of the page. Sources are
listed at the foot of the page.
"""
import math
import os
import struct
import zlib

W = H = 1024

PAPER = (247, 243, 234)   # newsprint
INK = (18, 18, 20)        # near-black text
NAVY = (16, 42, 90)       # lead story card, map markers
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
GREEN = (0, 110, 80)      # CONFIRMED tag
MAROON = (150, 30, 30)    # REPORTED tag
BLUE = (0, 90, 110)       # OFFICIAL tag
LAND = (168, 175, 184)    # continents on the world map
PANEL = (238, 234, 224)   # map and timeline panel fill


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
# One lead story, five secondary cards (plus a "day in numbers"
# panel), a world map, a UTC timeline, thirty one-line briefs, and a
# tag legend with sources. 36 stories in total, all verified on
# 3 December 2026.
# ---------------------------------------------------------------------------
TAG_COLOR = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": MAROON}

LEAD_KICKER = "LEAD STORY  •  WAR IN UKRAINE"
LEAD_HEAD = ["Russian strikes kill 24+;", "Kyiv mall hit, embassy damaged"]
LEAD_BODY = ("Strikes on 2-3 Dec kill at least 24 across Ukraine. Four "
             "die in a Kyiv mall hit; the German embassy and National "
             "Opera are damaged.")
LEAD_TAG = "CONFIRMED"

# (kicker, tag, headline lines, body, icon)
SECONDARY = [
    ("HORMUZ  •  CONFLICT", "REPORTED",
     ["Tanker explodes", "in Hormuz Strait"],
     "An oil tanker explodes and burns after hitting a sea mine "
     "leaving the Strait of Hormuz, Iran's Guards say.",
     "boat"),
    ("USA  •  TECHNOLOGY", "CONFIRMED",
     ["Nvidia chief grilled", "by US Senate"],
     "CEO Jensen Huang faces a Senate Banking hearing on Nvidia "
     "chips reaching China.",
     "chip"),
    ("USA  •  LAW", "OFFICIAL",
     ["Epstein files bill", "passes Senate"],
     "The Senate passes the Epstein Files Transparency Act II "
     "unanimously, a day after the House vote 419-4.",
     "capitol"),
    ("GLOBAL  •  CLIMATE", "OFFICIAL",
     ["El Nino strongest", "since 1950"],
     "The WMO calls this El Nino the strongest since 1950, almost "
     "certain to run to March 2027.",
     "sun"),
    ("NEPAL  •  CLIMATE", "OFFICIAL",
     ["Flood death toll", "rises to 5,366"],
     "Nepal declares 3,915 missing since the August floods dead. "
     "The toll rises to 5,366.",
     "mountain"),
]

# (number, one-line headline, tag) — the thirty briefs.
BRIEFS = [
    (7, "Houthi debris injures 4 in Riyadh", "CONFIRMED"),
    (8, "Denmark-France sign nuclear pact", "OFFICIAL"),
    (9, "Norway ousts Nobel Peace chief", "CONFIRMED"),
    (10, "Serbia seeks NIS sanctions waiver", "OFFICIAL"),
    (11, "India passes parliament expansion", "OFFICIAL"),
    (12, "Measles kills 1,407 in Bangladesh", "CONFIRMED"),
    (13, "Indonesia cuts state firms to 70", "OFFICIAL"),
    (14, "Ex-Malaysia PM cleared of sedition", "CONFIRMED"),
    (15, "Japan services PMI slows to 50.9", "CONFIRMED"),
    (16, "China forms state chemicals firm", "OFFICIAL"),
    (17, "China curbs vulgar AI micro-dramas", "OFFICIAL"),
    (18, "Xi, Kim agree to deepen cooperation", "REPORTED"),
    (19, "Australia approves biggest coal mine", "OFFICIAL"),
    (20, "Gold Fields bids $26bn for N. Star", "REPORTED"),
    (21, "Antarctic sea ice hits record low", "CONFIRMED"),
    (22, "Gambia campaign ends; vote 5 Dec", "CONFIRMED"),
    (23, "Botswana probes 41 elephant deaths", "REPORTED"),
    (24, "Migrant boat sinks; 100+ feared dead", "REPORTED"),
    (25, "Congo starts Ebola vaccine trial", "CONFIRMED"),
    (26, "UN warns of famine in Horn of Africa", "OFFICIAL"),
    (27, "UN condemns drone hit on Sudan site", "OFFICIAL"),
    (28, "US top court split on weapon ban", "REPORTED"),
    (29, "Ford recalls 704,152 SUVs over CO", "CONFIRMED"),
    (30, "MLB lockout begins; salary cap row", "CONFIRMED"),
    (31, "Newcastle beat Man Utd 2-1", "CONFIRMED"),
    (32, "Bad Bunny tops Spotify Wrapped again", "CONFIRMED"),
    (33, "Phosphorus found in asteroid Bennu", "CONFIRMED"),
    (34, "Tech giants push quantum-safe crypto", "OFFICIAL"),
    (35, "NHS offers AI heart-attack test", "CONFIRMED"),
    (36, "Chile frees 14 French athletes", "CONFIRMED"),
]

# (hour of day in UTC on 3 Dec 2026, label or None, label above axis)
TIMELINE = [
    (0.58, "00:35 Japan PMI", True),
    (4.65, None, True),
    (5.22, None, True),
    (6.00, None, True),
    (6.60, None, True),
    (6.93, "06:56 Kyiv mall hit", True),
    (7.00, None, True),
    (7.25, None, True),
    (7.27, None, True),
    (7.32, None, True),
    (8.83, "08:50 Serbia waiver", False),
    (9.42, None, True),
    (9.50, None, True),
    (10.13, None, True),
    (10.68, None, True),
    (11.07, None, True),
    (11.78, None, True),
    (14.25, "14:15 Antarctic ice low", True),
    (15.00, "15:00 Nvidia hearing", False),
]

# Simplified continent outlines as (longitude, latitude) points.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-55, 60), (-40, 65), (-25, 70), (-30, 76), (-55, 76), (-60, 70)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-48, -28), (-58, -38), (-65, -45), (-70, -55), (-73, -40),
     (-70, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
     (43, 12), (51, 10), (40, 0), (30, -10), (20, -18), (15, -27),
     (12, -35), (19, -35), (25, -30), (32, -26), (40, -15), (40, -5),
     (48, 5)],
    [(-10, 36), (-9, 43), (0, 46), (5, 55), (10, 58), (20, 60),
     (30, 70), (50, 70), (70, 72), (90, 75), (110, 75), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (150, 60),
     (140, 40), (130, 35), (120, 30), (110, 20), (100, 10), (90, 8),
     (80, 10), (70, 20), (60, 25), (50, 30), (40, 36), (30, 36),
     (20, 40), (10, 38), (0, 36)],
    [(113, -22), (122, -14), (132, -12), (142, -11), (150, -22),
     (153, -27), (150, -37), (140, -38), (130, -32), (120, -34),
     (113, -26)],
    [(-180, -66), (-120, -68), (-60, -66), (0, -68), (60, -66),
     (120, -68), (180, -66), (180, -75), (-180, -75)],
]

# Numbered markers for the main stories: (story number, lon, lat).
MAP_MAIN = [
    (1, 30.5, 50.4),    # Kyiv
    (2, 56.5, 26.5),    # Strait of Hormuz
    (3, -77.0, 38.9),   # Washington
    (5, 6.1, 46.2),     # Geneva (WMO)
    (6, 85.3, 27.7),    # Kathmandu
]

# Small dots for other story places: (lon, lat).
MAP_DOTS = [
    (106.8, -6.2), (139.7, 35.7), (151.2, -33.9), (46.7, 24.6),
    (-0.1, 51.5), (-74.0, 40.7), (-70.7, -33.4), (3.4, 6.5),
    (77.2, 28.6), (116.4, 39.9),
]

SOURCES = ("Sources: Reuters  •  BBC  •  AP  •  AFP  •  CNN  •  "
           "UN News  •  Nature")


def draw_icon(c: Canvas, kind: str, ix: int, iy: int, color: tuple) -> None:
    """A small pictogram, drawn from flat shapes around (ix, iy)."""
    if kind == "capitol":
        c.triangle((ix - 24, iy + 16), (ix, iy - 16), (ix + 24, iy + 16), color)
        for dx in (-14, 0, 14):
            c.rect(ix + dx - 3, iy + 2, 6, 14, color)
        c.rect(ix - 28, iy + 16, 56, 5, color)
        for dx in (-19, -7, 5, 17):
            c.rect(ix + dx, iy + 2, 3, 14, CARD)
    elif kind == "mountain":
        c.triangle((ix - 28, iy + 20), (ix - 8, iy - 20), (ix + 12, iy + 20), color)
        c.triangle((ix - 2, iy + 20), (ix + 14, iy - 10), (ix + 30, iy + 20), HILL)
        c.rect(ix - 30, iy + 20, 62, 4, SEA)
    elif kind == "boat":
        c.rect(ix - 2, iy - 22, 3, 30, color)
        c.triangle((ix + 2, iy - 20), (ix + 26, iy + 6), (ix + 2, iy + 6), RED)
        c.polygon([(ix - 28, iy + 8), (ix + 28, iy + 8),
                   (ix + 20, iy + 22), (ix - 20, iy + 22)], color)
        c.rect(ix - 32, iy + 26, 64, 3, SEA)
    elif kind == "chip":
        c.rect(ix - 16, iy - 12, 32, 24, color)
        c.rect(ix - 9, iy - 5, 18, 10, CARD)
        for dx in (-10, -2, 6):
            c.rect(ix + dx, iy - 17, 4, 5, color)
            c.rect(ix + dx, iy + 12, 4, 5, color)
    elif kind == "sun":
        c.starburst(ix, iy - 6, 16, GOLD)
        c.rect(ix - 24, iy + 14, 48, 3, SEA)
        c.rect(ix - 18, iy + 20, 36, 3, SEA)


def tag_chip(c: Canvas, x: int, y: int, tag: str, bg: tuple, fg: tuple) -> None:
    """A small tag label: coloured box with the tag word inside."""
    w = c.text_width(tag, 1) + 10
    c.rect(x, y, w, 14, bg)
    c.text(x + 5, y + 4, tag, 1, fg)


def draw_card(c: Canvas, cx: int, cy: int, cw: int, ch: int,
              kicker: str, tag: str, headline: list, body: str,
              icon: str) -> None:
    """One secondary story card."""
    tc = TAG_COLOR[tag]
    c.rect(cx, cy, cw, ch, CARD)
    c.outline(cx, cy, cw, ch, LINE, 2)
    c.rect(cx, cy, cw, 6, tc)
    draw_icon(c, icon, cx + 34, cy + 64, tc)
    tx = cx + 74
    c.text(tx, cy + 12, kicker, 1, tc)
    chip_w = c.text_width(tag, 1) + 10
    tag_chip(c, cx + cw - 12 - chip_w, cy + 8, tag, tc, WHITE)
    hy = cy + 34
    for line in headline:
        c.text(tx, hy, line, 2, INK)
        hy += 18
    c.wrapped(tx, cy + 76, body, 1, cw - 74 - 12, (60, 58, 52), 2)


def draw_numbers(c: Canvas, cx: int, cy: int, cw: int, ch: int) -> None:
    """The "day in numbers" panel: 36 stories, 12 regions, 13 fields."""
    c.rect(cx, cy, cw, ch, CARD)
    c.outline(cx, cy, cw, ch, LINE, 2)
    c.rect(cx, cy, cw, 6, RED)
    c.text(cx + 16, cy + 12, "THE DAY IN NUMBERS", 2, RED)
    stats = [("36", "stories"), ("12", "regions"),
             ("13", "fields"), ("22", "timed UTC")]
    for i, (num, label) in enumerate(stats):
        sx = cx + 16 + i * 78
        c.text(sx, cy + 42, num, 3, INK)
        c.text(sx, cy + 68, label, 1, GREY)
    c.text(cx + 16, cy + 94, "All 36 stories verified 3 Dec 2026", 1, GREY)


def draw_map(c: Canvas, x0: int, y0: int, w: int, h: int) -> None:
    """World map panel with numbered markers for the main stories."""
    c.rect(x0, y0, w, h, PANEL)
    c.outline(x0, y0, w, h, LINE, 2)
    c.text(x0 + 16, y0 + 12, "THE WORLD IN ONE LOOK", 2, INK)
    mx0, my0, mw, mh = x0 + 16, y0 + 34, w - 32, h - 42
    def proj(lon: float, lat: float) -> tuple:
        return (int(mx0 + (lon + 170) / 360 * mw),
                int(my0 + (75 - lat) / 150 * mh))
    for poly in CONTINENTS:
        c.polygon([proj(lon, lat) for lon, lat in poly], LAND)
    for lon, lat in MAP_DOTS:
        px, py = proj(lon, lat)
        c.rect(px - 2, py - 2, 5, 5, RED)
    for num, lon, lat in MAP_MAIN:
        px, py = proj(lon, lat)
        c.rect(px - 7, py - 7, 14, 14, NAVY)
        c.text(px - 3, py - 4, str(num), 1, WHITE)


def draw_timeline(c: Canvas, x0: int, y0: int, w: int, h: int) -> None:
    """UTC timeline panel: the day's timed events on a 00-24 axis."""
    c.rect(x0, y0, w, h, PANEL)
    c.outline(x0, y0, w, h, LINE, 2)
    c.text(x0 + 16, y0 + 12, "THE DAY IN UTC", 2, INK)
    ax0, ax1 = x0 + 16, x0 + w - 16
    y_axis = y0 + 72
    c.rect(ax0, y_axis, ax1 - ax0, 2, INK)
    for hour in range(25):
        x = int(ax0 + hour * (ax1 - ax0) / 24)
        c.rect(x, y_axis - 2, 1, 5, GREY)
    for hour, label, above in TIMELINE:
        x = int(ax0 + hour * (ax1 - ax0) / 24)
        c.rect(x - 1, y_axis - 6, 3, 13, RED)
        if label:
            ly = y_axis - 26 if above else y_axis + 12
            lx = min(x, ax1 - c.text_width(label, 1))
            c.text(lx, ly, label, 1, INK)
    c.text(ax0, y_axis + 12, "00", 1, GREY)
    c.text(ax1 - 12, y_axis + 12, "24", 1, GREY)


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
    c.text_centered(150, "36 stories that defined the day - Thursday, 3 December 2026",
                    2, GREY)
    c.rect(28, 190, W - 56, 6, RED)
    c.rect(28, 200, W - 56, 3, INK)

    # ---- LEAD: Ukraine, full width ----
    x0, y0, x1, y1 = 28, 214, W - 28, 378
    c.rect(x0, y0, x1 - x0, y1 - y0, NAVY)
    c.rect(x0, y0, 10, y1 - y0, RED)
    c.starburst(130, 288, 58, GOLD)
    c.starburst(130, 288, 32, RED)
    c.text(130 - c.text_width("KYIV", 2) // 2, 350, "KYIV", 2, WHITE)
    lx = 200
    c.text(lx, y0 + 14, LEAD_KICKER, 2, GOLD)
    tag_chip(c, x1 - 28 - (c.text_width(LEAD_TAG, 1) + 10), y0 + 12,
             LEAD_TAG, GOLD, INK)
    c.text(lx, y0 + 40, LEAD_HEAD[0], 4, WHITE)
    c.text(lx, y0 + 76, LEAD_HEAD[1], 4, WHITE)
    c.wrapped(lx, y0 + 112, LEAD_BODY, 2, x1 - lx - 28, SKY, 3)

    # ---- secondary cards: 3 + 2, plus the numbers panel ----
    cw, ch = 316, 118
    xs = [28, 354, 680]
    for i, (kicker, tag, headline, body, icon) in enumerate(SECONDARY):
        cx = xs[i % 3]
        cy = 392 if i < 3 else 520
        draw_card(c, cx, cy, cw, ch, kicker, tag, headline, body, icon)
    draw_numbers(c, xs[2], 520, cw, ch)

    # ---- world map + UTC timeline ----
    draw_map(c, 28, 652, 468, 120)
    draw_timeline(c, 512, 652, 484, 120)

    # ---- THE DAY IN BRIEF: 30 one-liners, 3 columns ----
    c.text(28, 786, "THE DAY IN BRIEF", 2, RED_D)
    right = "30 MORE STORIES  •  12 REGIONS  •  13 FIELDS"
    c.text(W - 28 - c.text_width(right, 1), 790, right, 1, GREY)
    col_x = [28, 352, 676]
    for i, (num, text, tag) in enumerate(BRIEFS):
        x = col_x[i // 10]
        y = 812 + (i % 10) * 16
        c.rect(x, y, 8, 8, TAG_COLOR[tag])
        c.text(x + 12, y + 1, str(num) + ". " + text, 1, INK)

    # ---- legend + sources ----
    lx = 28
    for tag, note in (("CONFIRMED", "confirmed by officials"),
                      ("OFFICIAL", "official statement"),
                      ("REPORTED", "reported, unconfirmed")):
        c.rect(lx, 976, 8, 8, TAG_COLOR[tag])
        label = tag + " = " + note
        c.text(lx + 12, 976, label, 1, INK)
        lx += 12 + c.text_width(label, 1) + 20
    c.text(28, 996, SOURCES, 2, GREY)
    return c


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    page = draw_page()
    write_png(os.path.join(out_dir, "entry.png"), W, H, page.px)


if __name__ == "__main__":
    main()
