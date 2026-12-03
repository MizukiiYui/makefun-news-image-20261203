#!/usr/bin/env python3
"""Build the entry image for make.fun bounty news-image-20261203.

Renders a 1024x1024 newspaper-style summary of world news on
Thursday 3 December 2026, using only Pillow + DejaVu fonts (both
present on the build machine). Output is deterministic: fixed
layout, fixed text, no timestamps, no randomness.

Run:  python3 build_image.py   -> writes entry.png next to this file.
The submitted program (main.py) does NOT run this script in the
grader; it copies the pre-rendered entry.png with the stdlib only,
so grading needs no fonts, no Pillow and no network.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 234)      # paper
INK = (18, 18, 20)
NAVY = (16, 42, 90)
RED = (178, 34, 34)
RED_D = (140, 22, 22)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)
LINE = (200, 194, 180)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, font, width, fill=INK, spacing=4):
    x, y = xy
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y


def burst(draw, cx, cy, r, fill):
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- top black bar ----
    d.rectangle([0, 0, W, 58], fill=INK)
    d.text((28, 17), "WORLD NEWS  •  THURSDAY", font=F(SANS_B, 24), fill=WHITE)
    d.text((W - 28 - d.textlength("3 DECEMBER 2026", font=F(SANS_B, 24)), 17),
           "3 DECEMBER 2026", font=F(SANS_B, 24), fill=GOLD)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = F(SERIF_B, 76)
    d.text(((W - d.textlength(title, font=tf)) / 2, 64), title, font=tf, fill=INK)
    sub = "Five stories that defined the day  —  Thursday, 3 December 2026"
    sf = F(SERIF, 27)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 150), sub, font=sf, fill=GREY)
    d.rectangle([28, 190, W - 28, 196], fill=RED)
    d.rectangle([28, 200, W - 28, 203], fill=INK)

    # ---- LEAD: Ukraine (full width) ----
    x0, y0, x1, y1 = 28, 214, W - 28, 440
    d.rectangle([x0, y0, x1, y1], fill=NAVY)
    d.rectangle([x0, y0, x0 + 10, y1], fill=RED)
    # explosion icon
    burst(d, 130, 300, 58, GOLD)
    burst(d, 130, 300, 32, RED)
    d.text((130, 372), "KYIV", font=F(SANS_B, 22), fill=WHITE, anchor="mm")
    # lead text
    lx = 225
    d.text((lx, y0 + 16), "LEAD STORY  •  WAR IN UKRAINE", font=F(SANS_B, 24), fill=GOLD)
    d.text((lx, y0 + 48), "Russian strikes kill 25+;", font=F(SERIF_B, 40), fill=WHITE)
    d.text((lx, y0 + 92), "Kyiv mall hit, embassy damaged", font=F(SERIF_B, 40), fill=WHITE)
    body = ("Drones and missiles hit Kyiv, Kharkiv and other cities. Four "
            "died when a Kyiv shopping centre was struck; the German "
            "embassy was damaged. The US warns the war risks spreading.")
    draw_wrapped(d, (lx, y0 + 146), body, F(SANS, 20), x1 - lx - 28, fill=(225, 228, 235), spacing=3)

    # ---- 2x2 grid ----
    cards = [
        ("USA  •  WASHINGTON", RED_D, "Epstein files bill\npasses Congress",
         "The Senate votes unanimously for the Epstein Files Transparency "
         "Act II — a day after the House passed it 419–4. It now goes to "
         "President Trump.", "capitol"),
        ("NEPAL  •  DISASTER", (0, 110, 80), "Flood death toll\nnearly doubles",
         "Nepal declares 3,915 people missing since the August floods "
         "dead. The toll rises to 5,366 — one of the country's worst "
         "disasters.", "mountain"),
        ("MAURITANIA  •  MIGRANTS", (0, 90, 110), "Boat capsizes;\n50+ feared dead",
         "A migrant boat bound for Spain capsizes off Mauritania. At "
         "least 50 are confirmed dead; officials fear the toll could "
         "reach 224.", "boat"),
        ("BEIJING  •  DIPLOMACY", (150, 30, 30), "Kim meets Xi in\nfirst state visit",
         "North Korea's Kim Jong Un makes his first state visit to China "
         "in 44 years — red-carpet welcome, summit and banquet with "
         "President Xi.", "flags"),
    ]
    gx, gy = 28, 454
    cw, ch, gap = 472, 200, 16
    for i, (kicker, kc, headline, body, icon) in enumerate(cards):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=kc)
        # icon strip on left (72px wide)
        ix = cx + 46
        iy = cy + 78
        if icon == "capitol":
            d.polygon([(ix - 34, iy + 26), (ix - 34, iy + 6), (ix, iy - 22), (ix + 34, iy + 6), (ix + 34, iy + 26)], fill=kc)
            for dx in (-22, 0, 22):
                d.rectangle([ix + dx - 4, iy + 8, ix + dx + 4, iy + 26], fill=kc)
            d.rectangle([ix - 38, iy + 26, ix + 38, iy + 32], fill=kc)
        elif icon == "mountain":
            d.polygon([(ix - 40, iy + 30), (ix - 8, iy - 28), (ix + 18, iy + 30)], fill=kc)
            d.polygon([(ix - 4, iy + 30), (ix + 18, iy - 14), (ix + 42, iy + 30)], fill=(90, 130, 170))
            d.rectangle([ix - 42, iy + 30, ix + 44, iy + 36], fill=(40, 110, 160))
        elif icon == "boat":
            d.polygon([(ix, iy - 30), (ix, iy + 12)], fill=kc, width=4)
            d.polygon([(ix + 2, iy - 28), (ix + 34, iy + 8), (ix + 2, iy + 8)], fill=RED)
            d.polygon([(ix - 40, iy + 12), (ix + 40, iy + 12), (ix + 28, iy + 32), (ix - 28, iy + 32)], fill=kc)
            d.rectangle([ix - 46, iy + 38, ix + 46, iy + 42], fill=(40, 110, 160))
        elif icon == "flags":
            d.rectangle([ix - 38, iy - 28, ix - 34, iy + 34], fill=INK)
            d.rectangle([ix + 6, iy - 28, ix + 10, iy + 34], fill=INK)
            d.polygon([(ix - 34, iy - 28), (ix - 2, iy - 28), (ix - 2, iy - 4), (ix - 34, iy - 4)], fill=RED)
            d.polygon([(ix + 10, iy - 28), (ix + 42, iy - 28), (ix + 42, iy - 4), (ix + 10, iy - 4)], fill=GOLD)
            d.text((ix + 2, iy + 48), "44 yrs", font=F(SANS_B, 18), fill=INK, anchor="mm")
        tx = cx + 104
        d.text((tx, cy + 16), kicker, font=F(SANS_B, 19), fill=kc)
        hy = cy + 42
        for line in headline.split("\n"):
            d.text((tx, hy), line, font=F(SERIF_B, 29), fill=INK)
            hy += 36
        draw_wrapped(d, (tx, hy + 6), body, F(SANS, 18), cx + cw - tx - 18, fill=(60, 58, 52), spacing=2)

    # ---- footer strip: also today ----
    fy = 454 + 2 * ch + gap + 14  # 884
    d.rectangle([28, fy, W - 28, fy + 2], fill=INK)
    d.text((28, fy + 12), "ALSO TODAY", font=F(SANS_B, 22), fill=RED_D)
    also = ("Warren Buffett dies at 96 (1 Dec)  •  Houthi missile debris injures 4 in Riyadh  •  "
            "Google launches Gemini 4  •  Gaza storm floods 20,000 shelters")
    draw_wrapped(d, (28, fy + 42), also, F(SANS, 18), W - 56, fill=GREY, spacing=2)
    d.text((28, H - 30), "Sources: Reuters  •  BBC  •  CNN  •  Al Jazeera  •  Berkshire Hathaway",
           font=F(SANS, 15), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
