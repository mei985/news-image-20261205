#!/usr/bin/env python3
"""Draw a one-page newspaper front page summarising 5 December 2026.

Renders entry.png (1024x1024) with Pillow. All artwork is drawn with
simple shapes; all stories are real reporting from 4-5 December 2026.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 36
CONTENT = W - 2 * MARGIN  # 952

PAPER = (247, 243, 234)
INK = (17, 17, 17)
GREY = (90, 88, 82)
RULE = (40, 40, 40)
ACCENT = (140, 30, 25)
SEA = (52, 96, 120)
SEA_DARK = (32, 66, 88)
SKY = (214, 226, 228)
SAND = (226, 214, 190)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def text_height(fnt):
    asc, desc = fnt.getmetrics()
    return asc + desc


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- outer frame -------------------------------------------------
    d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)

    # ---- masthead ----------------------------------------------------
    title_f = font(SERIF_B, 62)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 30), title, font=title_f, fill=INK)

    d.line([(MARGIN, 108), (W - MARGIN, 108)], fill=RULE, width=1)

    date_f = font(SANS, 19)
    dateline = "SATURDAY 5 DECEMBER 2026"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 118), dateline, font=date_f, fill=INK)
    tag_f = font(SERIF_I, 15)
    d.text((MARGIN, 121), "All the world's news, on one page.", font=tag_f, fill=GREY)
    price = "No. 340"
    pw = d.textlength(price, font=tag_f)
    d.text((W - MARGIN - pw, 121), price, font=tag_f, fill=GREY)

    d.line([(MARGIN, 146), (W - MARGIN, 146)], fill=RULE, width=3)

    # ---- lead story --------------------------------------------------
    y = 162
    kick_f = font(SANS_B, 15)
    d.text((MARGIN, y), "IRAN  ·  STRAIT OF HORMUZ", font=kick_f, fill=ACCENT)
    y += 26

    head_f = font(SERIF_B, 41)
    headline = "THREE TANKERS HIT MINES\nIN THE STRAIT OF HORMUZ"
    y = draw_wrapped(d, MARGIN, y, headline, head_f, CONTENT, INK, 48)
    y += 10

    # ---- drawn illustration: tanker, smoke and a mine at sea ---------
    ix0, ix1 = MARGIN, W - MARGIN
    iy0, iy1 = y, y + 132
    d.rectangle([ix0, iy0, ix1, iy1], outline=RULE, width=1)
    # sky
    d.rectangle([ix0 + 1, iy0 + 1, ix1 - 1, iy0 + 52], fill=SKY)
    # low sun
    d.ellipse([ix1 - 150, iy0 + 12, ix1 - 108, iy0 + 54], fill=(232, 178, 90))
    # distant headland
    d.polygon([(ix0 + 1, iy0 + 52), (ix0 + 210, iy0 + 18),
               (ix0 + 420, iy0 + 52)], fill=(150, 160, 150))
    # sea
    d.rectangle([ix0 + 1, iy0 + 53, ix1 - 1, iy1 - 1], fill=SEA)
    for wy in (iy0 + 66, iy0 + 84, iy0 + 104):
        for wx in range(ix0 + 20, ix1 - 40, 74):
            d.arc([wx, wy, wx + 46, wy + 12], 180, 360,
                  fill=(190, 215, 225), width=2)
    # tanker hull and deck
    hull_y = iy0 + 62
    d.polygon([(ix0 + 120, hull_y), (ix0 + 700, hull_y),
               (ix0 + 672, hull_y + 34), (ix0 + 148, hull_y + 34)],
              fill=(38, 38, 40))
    d.rectangle([ix0 + 560, hull_y - 26, ix0 + 640, hull_y], fill=(60, 60, 62))
    d.rectangle([ix0 + 596, hull_y - 44, ix0 + 606, hull_y - 26],
                fill=(60, 60, 62))
    # cargo tanks
    for tx in (200, 280, 360, 440):
        d.ellipse([ix0 + tx, hull_y - 14, ix0 + tx + 58, hull_y],
                  fill=(120, 122, 118))
    # smoke plume rising from the funnel, just left of the sun
    smoke = [(580, 4, 40), (608, 14, 50), (640, 26, 34)]
    for sx, sy, sr in smoke:
        d.ellipse([ix0 + sx, iy0 + sy, ix0 + sx + sr, iy0 + sy + sr],
                  fill=(110, 110, 105))
    # naval mine in the foreground water
    mx, my = ix0 + 800, iy1 - 34
    d.ellipse([mx - 15, my - 15, mx + 15, my + 15], fill=(25, 25, 25))
    for ang in range(0, 360, 45):
        import math
        r = math.radians(ang)
        x2 = mx + int(21 * math.cos(r))
        y2 = my + int(21 * math.sin(r))
        d.line([(mx, my), (x2, y2)], fill=(25, 25, 25), width=3)
    d.ellipse([mx - 15, my - 15, mx + 15, my + 15], outline=(200, 200, 200),
              width=1)
    # caption
    cap_f = font(SERIF_I, 13)
    cap = "An oil tanker in the Strait of Hormuz. Illustration."
    d.text((ix0 + 8, iy1 - 20), cap, font=cap_f, fill=(235, 235, 230))
    y = iy1 + 14

    # ---- lead deck ---------------------------------------------------
    deck_f = font(SERIF, 20)
    deck = ("Iran's Revolutionary Guards say three oil tankers exploded and "
            "caught fire after striking mines since Thursday night. The "
            "vessels were not named, and Reuters said it could not "
            "independently verify the claim.")
    y = draw_wrapped(d, MARGIN, y, deck, deck_f, CONTENT, INK, 26)
    y += 12
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 14

    # ---- grid: 4 columns x 2 rows ------------------------------------
    grid = [
        ("LEBANON",
         "Grenade attack wounds three soldiers in Beirut",
         "Troops were hit on the airport road during Hezbollah protests; "
         "the army is investigating.",
         "Al Jazeera"),
        ("MARKETS",
         "Bitcoin sinks below $50,000",
         "The coin fell 7.4% to $49,752, its worst week since 2022, on "
         "fears AI could crack encryption.",
         "The Wall Street Journal"),
        ("UNITED STATES",
         "Bolton jailed for six months",
         "The ex-Trump adviser was sentenced for mishandling classified "
         "material and fined $2.25m.",
         "Associated Press · CNN"),
        ("ECONOMY",
         "US jobs stall as 6,000 posts go",
         "November payrolls missed forecasts badly; the jobless rate "
         "slipped to 4%.",
         "Dow Jones · Labor Dept."),
        ("RUSSIA",
         "Five dead in fire at nuclear centre",
         "A fire at the Sarov research centre killed five staff; officials "
         "say radiation is normal.",
         "Associated Press"),
        ("INDONESIA",
         "Papua unrest toll rises to 62",
         "Police raised the death toll after days of unrest in the Papua "
         "region.",
         "Associated Press"),
        ("VENEZUELA",
         "González returns from exile",
         "The opposition leader widely seen as the election winner is back "
         "after two years away.",
         "BBC"),
        ("NORWAY",
         "Nobel Peace chair ousted in a first",
         "The committee chair was denied a second term, a first in the "
         "prize's 125-year history.",
         "Associated Press"),
    ]

    cols = 4
    gutter = 16
    cell_w = (CONTENT - (cols - 1) * gutter) // cols  # 226
    row_h = 148
    gkick_f = font(SANS_B, 12)
    ghead_f = font(SERIF_B, 18)
    gdeck_f = font(SANS, 13)
    gsrc_f = font(SERIF_I, 12)

    grid_top = y
    for idx, (kicker, head, deck_text, src) in enumerate(grid):
        row, col = divmod(idx, cols)
        cx = MARGIN + col * (cell_w + gutter)
        cy = grid_top + row * (row_h + 12)
        d.text((cx, cy), kicker, font=gkick_f, fill=ACCENT)
        cy += 18
        cy = draw_wrapped(d, cx, cy, head, ghead_f, cell_w, INK, 22,
                          max_lines=3)
        cy += 4
        cy = draw_wrapped(d, cx, cy, deck_text, gdeck_f, cell_w, GREY, 17,
                          max_lines=3)
        cy += 4
        d.text((cx, cy), src, font=gsrc_f, fill=GREY)
        if col < cols - 1:
            d.line([(cx + cell_w + 8, grid_top + row * (row_h + 12)),
                    (cx + cell_w + 8,
                     grid_top + row * (row_h + 12) + row_h - 6)],
                   fill=(200, 196, 186), width=1)
    y = grid_top + 2 * row_h + 12 + 8
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 12

    # ---- Also Today strip --------------------------------------------
    at_f = font(SANS_B, 14)
    d.text((MARGIN, y), "ALSO TODAY", font=at_f, fill=ACCENT)
    y += 24
    also = [
        "India passes women's reservation and delimitation bills.",
        "Chess: Gukesh and Sindarov draw Game 9; Sindarov leads by two.",
        "Russia summons UK and French envoys over a fake transcript.",
        "Philippine VP Sara Duterte testifies at her impeachment trial.",
    ]
    ait_f = font(SANS, 13)
    ay = y
    for i, item in enumerate(also):
        cx = MARGIN + i * (cell_w + gutter)
        ay = draw_wrapped(d, cx, y, item, ait_f, cell_w, INK, 17,
                          max_lines=3)
    y = ay + 10
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 10

    # ---- sources footer ----------------------------------------------
    src_f = font(SANS, 12)
    sources = ("Sources: Reuters · Al Jazeera · The Wall Street Journal · "
               "Associated Press · CNN · BBC · Dow Jones Newswires · "
               "The Hindu · Xinhua")
    y = draw_wrapped(d, MARGIN, y, sources, src_f, CONTENT, GREY, 16)
    y += 4
    note_f = font(SERIF_I, 12)
    note = ("All stories are real reporting from 4–5 December 2026. "
            "No invented quotes or figures.")
    d.text((MARGIN, y), note, font=note_f, fill=GREY)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
