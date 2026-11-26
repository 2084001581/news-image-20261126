#!/usr/bin/env python3
"""Build the entry image for make.fun bounty news-image-20261126.

Draws a newspaper-front-page style infographic (1024x1024 PNG) summing up
the world news of Thursday 26 November 2026, as reported that day by
Reuters and the Associated Press. Run: python3 build_image.py
Writes entry.png next to this file (and a copy under assets/).
Only third-party dependency is Pillow, used at build time only; the
submitted entry program (main.py) is standard-library only.
"""

from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W, H = 1024, 1024
PAPER = (248, 245, 236)
INK = (24, 24, 28)
MUTED = (96, 92, 84)
RED = (178, 34, 44)
NAVY = (18, 38, 68)
RULE = (24, 24, 28)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


# ---------------------------------------------------------------- icons
def icon_ship(d, x, y, s, color):
    d.polygon([(x + 6, y + s * 0.55), (x + s - 6, y + s * 0.55),
               (x + s * 0.78, y + s * 0.78), (x + s * 0.22, y + s * 0.78)], fill=color)
    d.rectangle([x + s * 0.42, y + s * 0.28, x + s * 0.60, y + s * 0.55], fill=color)
    for i in range(3):
        yy = y + s * (0.86 + 0.0) + i * 0  # single wave row
    for cx in (0.25, 0.5, 0.75):
        d.arc([x + s * (cx - 0.11), y + s * 0.80, x + s * (cx + 0.11), y + s * 0.98], 0, 180, fill=color, width=3)


def icon_wheat(d, x, y, s, color):
    cx = x + s / 2
    d.line([(cx, y + s * 0.95), (cx, y + s * 0.25)], fill=color, width=4)
    for i, yy in enumerate((0.30, 0.48, 0.66)):
        d.line([(cx, y + s * (yy + 0.16)), (cx - s * 0.20, y + s * yy)], fill=color, width=4)
        d.line([(cx, y + s * (yy + 0.16)), (cx + s * 0.20, y + s * yy)], fill=color, width=4)
    d.line([(cx, y + s * 0.25), (cx, y + s * 0.05)], fill=color, width=4)


def icon_rocket(d, x, y, s, color):
    cx = x + s / 2
    d.ellipse([cx - s * 0.16, y + s * 0.06, cx + s * 0.16, y + s * 0.62], fill=color)
    d.polygon([(cx - s * 0.16, y + s * 0.48), (cx - s * 0.34, y + s * 0.74), (cx - s * 0.16, y + s * 0.70)], fill=color)
    d.polygon([(cx + s * 0.16, y + s * 0.48), (cx + s * 0.34, y + s * 0.74), (cx + s * 0.16, y + s * 0.70)], fill=color)
    d.ellipse([cx - s * 0.07, y + s * 0.22, cx + s * 0.07, y + s * 0.36], fill=(248, 245, 236))
    d.polygon([(cx - s * 0.08, y + s * 0.74), (cx + s * 0.08, y + s * 0.74), (cx, y + s * 0.97)], fill=(230, 126, 34))


def icon_flame(d, x, y, s, color):
    cx = x + s / 2
    d.polygon([(cx, y + s * 0.04), (cx + s * 0.26, y + s * 0.52),
               (cx + s * 0.20, y + s * 0.80), (cx + s * 0.08, y + s * 0.94),
               (cx - s * 0.08, y + s * 0.94), (cx - s * 0.20, y + s * 0.80),
               (cx - s * 0.26, y + s * 0.52)], fill=color)
    d.ellipse([cx - s * 0.10, y + s * 0.58, cx + s * 0.10, y + s * 0.92], fill=(243, 156, 18))


def icon_virus(d, x, y, s, color):
    import math
    cx, cy = x + s / 2, y + s / 2
    for a in range(0, 360, 45):
        rad = math.radians(a)
        x1, y1 = cx + 0.20 * s * math.cos(rad), cy + 0.20 * s * math.sin(rad)
        x2, y2 = cx + 0.36 * s * math.cos(rad), cy + 0.36 * s * math.sin(rad)
        d.line([(x1, y1), (x2, y2)], fill=color, width=4)
        d.ellipse([x2 - 5, y2 - 5, x2 + 5, y2 + 5], fill=color)
    d.ellipse([cx - s * 0.20, cy - s * 0.20, cx + s * 0.20, cy + s * 0.20], fill=color)


def icon_flower(d, x, y, s, color):
    import math
    cx, cy = x + s / 2, y + s / 2
    for a in range(0, 360, 72):
        rad = math.radians(a)
        px, py = cx + 0.22 * s * math.cos(rad), cy + 0.22 * s * math.sin(rad)
        d.ellipse([px - s * 0.14, py - s * 0.14, px + s * 0.14, py + s * 0.14], fill=color)
    d.ellipse([cx - s * 0.11, cy - s * 0.11, cx + s * 0.11, cy + s * 0.11], fill=(243, 156, 18))


ICONS = {
    "ship": icon_ship, "wheat": icon_wheat, "rocket": icon_rocket,
    "flame": icon_flame, "virus": icon_virus, "flower": icon_flower,
}

PANELS = [
    ("MIDDLE EAST · ENERGY", (178, 34, 44), "ship",
     "Two tankers hit sea mines in the Strait of Hormuz",
     "Iran's Revolutionary Guards say two oil tankers exploded and caught fire near Oman's Khasab port. Oil climbs on supply fears."),
    ("UKRAINE WAR", (70, 90, 140), "wheat",
     "Russia strikes two grain ships near Odesa",
     "An overnight attack hits foreign cargo ships carrying more than 100,000 tons of grain at Ukraine's Black Sea ports."),
    ("SPACE · ASIA", (18, 38, 68), "rocket",
     "China launches Shenzhou 24 crewed mission",
     "Two Chinese astronauts and the first Pakistani astronaut lift off for China's space station; Pakistan congratulates Beijing."),
    ("EGYPT · DISASTER", (196, 110, 20), "flame",
     "Fuel tanker crash near Cairo kills at least 31",
     "A tanker overturned and ignited a massive fire on a highway ringing Cairo. Egypt detains the driver suspected of causing it."),
    ("HEALTH · AFRICA", (30, 120, 90), "virus",
     "Congo Ebola outbreak reaches 12,000 cases",
     "The outbreak keeps spreading as violence in the east forces some response teams to evacuate."),
    ("ASIA · REMEMBRANCE", (130, 70, 140), "flower",
     "Hong Kong marks deadly fire anniversary",
     "Residents offer flowers and prayers for the victims of the city's deadliest fire in decades, a year on."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 38  # margin

    # ------------------------------------------------ masthead
    centered(d, 26, "ONE DAY · ONE PAGE · THE WORLD IN BRIEF", font(SANS_B, 19), RED)
    title = "THE WORLD ON 26 NOVEMBER 2026"
    tf = font(SERIF_B, 47)
    while d.textlength(title, font=tf) > W - 2 * M:
        tf = font(SERIF_B, tf.size - 1)
    centered(d, 54, title, tf, INK)
    centered(d, 116, "Thursday — the day's most consequential stories, as reported on 26 November 2026",
             font(SERIF, 19), MUTED)
    d.line([(M, 148), (W - M, 148)], fill=RULE, width=5)
    d.line([(M, 156), (W - M, 156)], fill=RULE, width=2)

    # ------------------------------------------------ lead story
    y0 = 172
    d.rectangle([M, y0, W - M, y0 + 168], fill=NAVY)
    d.text((M + 24, y0 + 14), "TOP STORY · TRADE", font=font(SANS_B, 19), fill=(255, 196, 64))
    lead_h = "US unveils sweeping new tariffs on 14 trading partners"
    ly = y0 + 42
    for line in wrap(d, lead_h, font(SERIF_B, 30), W - 2 * M - 48):
        d.text((M + 24, ly), line, font=font(SERIF_B, 30), fill=(255, 255, 255))
        ly += 36
    lead_s = ("Washington says the duties answer subsidised excess factory capacity. China faces the "
              "highest rate at 20%; the EU, Taiwan and Brazil are also on the list.")
    for line in wrap(d, lead_s, font(SANS, 18), W - 2 * M - 48)[:2]:
        d.text((M + 24, ly + 6), line, font=font(SANS, 18), fill=(214, 222, 236))
        ly += 24

    # ------------------------------------------------ panels grid
    grid_y = y0 + 184
    col_w = (W - 2 * M - 18) // 2
    row_h = 150
    for i, (label, color, icon, head, body) in enumerate(PANELS):
        cx = M + (i % 2) * (col_w + 18)
        cy = grid_y + (i // 2) * (row_h + 14)
        d.rectangle([cx, cy, cx + col_w, cy + row_h], outline=(196, 190, 174), width=2)
        d.rectangle([cx, cy, cx + col_w, cy + 6], fill=color)
        # icon chip
        chip = 62
        d.rectangle([cx + 14, cy + 22, cx + 14 + chip, cy + 22 + chip], fill=(255, 255, 255), outline=color, width=2)
        ICONS[icon](d, cx + 20, cy + 28, chip - 12, color)
        tx = cx + 14 + chip + 14
        tw = col_w - (tx - cx) - 12
        d.text((tx, cy + 18), label, font=font(SANS_B, 15), fill=color)
        hy = cy + 42
        for line in wrap(d, head, font(SERIF_B, 20), tw)[:2]:
            d.text((tx, hy), line, font=font(SERIF_B, 20), fill=INK)
            hy += 25
        by = cy + 94
        for line in wrap(d, body, font(SANS, 15), col_w - 28)[:3]:
            d.text((cx + 14, by), line, font=font(SANS, 15), fill=(52, 50, 46))
            by += 19

    # ------------------------------------------------ bottom band
    by0 = grid_y + 3 * (row_h + 14) + 2
    d.rectangle([M, by0, W - M, by0 + 64], fill=(238, 232, 216))
    d.text((M + 16, by0 + 8), "AMERICAS · THANKSGIVING", font=font(SANS_B, 15), fill=RED)
    band = ("Stormy weather postpones New York's Macy's Thanksgiving Day Parade to Saturday — "
            "the first postponement in its 100-year history.")
    yy = by0 + 30
    for line in wrap(d, band, font(SANS, 16), W - 2 * M - 32)[:2]:
        d.text((M + 16, yy), line, font=font(SANS, 16), fill=INK)
        yy += 20

    fy = by0 + 76
    ticker = ("ALSO TODAY:  Israeli strikes kill 8 in Gaza  ·  EU leaders divided over budget and a "
              "$49bn loan to Ukraine  ·  North Korea's Kim vows to build more nuclear weapons")
    for line in wrap(d, ticker, font(SANS_B, 15), W - 2 * M)[:2]:
        centered(d, fy, line, font(SANS_B, 15), MUTED)
        fy += 21
    d.line([(M, fy + 4), (W - M, fy + 4)], fill=RULE, width=2)
    centered(d, fy + 10, "Sources: Reuters and Associated Press reports of Thursday 26 November 2026",
             font(SANS, 14), MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    assets = os.path.join(HERE, "assets")
    os.makedirs(assets, exist_ok=True)
    img.save(os.path.join(assets, "entry.png"), "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
