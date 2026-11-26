#!/usr/bin/env python3
"""Draw a one-page newspaper front page summing up world news of
Thursday 26 November 2026. Original illustration made with Pillow only;
no photographs, no copied artwork. Output: entry.png (1024x1024)."""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (245, 239, 221)
INK = (25, 23, 19)
NAVY = (34, 52, 77)
NAVY_DARK = (24, 38, 58)
RED = (163, 51, 39)
GOLD = (200, 162, 74)
GOLD_LIGHT = (232, 205, 130)
GREY = (107, 101, 90)
SKY = (214, 224, 232)
EARTH = (146, 110, 72)
EARTH_DARK = (110, 80, 50)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw a wrapped paragraph; return the y just below it."""
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(d, x, y, text, fill=RED, size=13):
    fnt = font(SANS_B, size)
    d.text((x, y), text, font=fnt, fill=fill)
    return y + size + 8


def source_line(d, x, y, text, size=12):
    d.text((x, y), text, font=font(SANS, size), fill=GREY)
    return y + size + 4


def rotated_ellipse(d, cx, cy, rx, ry, deg, outline, width=2):
    pts = []
    a = math.radians(deg)
    for t in range(0, 361, 4):
        th = math.radians(t)
        px = rx * math.cos(th)
        py = ry * math.sin(th)
        pts.append((cx + px * math.cos(a) - py * math.sin(a),
                    cy + px * math.sin(a) + py * math.cos(a)))
    d.line(pts, fill=outline, width=width)


def draw_atom(d, cx, cy):
    """Original atom motif: nucleus with three tilted orbits."""
    for deg, col in ((0, GOLD_LIGHT), (60, (240, 240, 235)), (120, (150, 190, 220))):
        rotated_ellipse(d, cx, cy, 92, 34, deg, col, 2)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=GOLD)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(250, 235, 180))
    for deg in (0, 60, 120):
        a = math.radians(deg)
        ex = cx + 92 * math.cos(a)
        ey = cy + 92 * math.sin(a)
        d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(240, 240, 235))


def draw_defence(d, x, y, w, h):
    """Original sketch: a dome shield stopping an incoming missile arc."""
    d.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=1)
    gy = y + h - 26
    d.line([x, gy, x + w, gy], fill=INK, width=2)
    d.arc([x + w // 2 - 52, gy - 52, x + w // 2 + 52, gy + 52],
          start=180, end=360, fill=NAVY, width=3)
    d.line([x + w // 2, gy - 52, x + w // 2, gy - 62], fill=NAVY, width=2)
    # incoming dashed arc from upper right
    px, py = x + w - 14, y + 12
    for i in range(9):
        nx = px - 16
        ny = py + 9
        if i % 2 == 0:
            d.line([px, py, nx, ny], fill=RED, width=2)
        px, py = nx, ny
    bx, by = px, py
    for dx, dy in ((0, -11), (0, 11), (-11, 0), (11, 0),
                   (-8, -8), (8, -8), (-8, 8), (8, 8)):
        d.line([bx, by, bx + dx, by + dy], fill=RED, width=2)
    d.polygon([(x + 26, gy - 4), (x + 40, gy - 4), (x + 33, gy - 16)],
              fill=NAVY)
    d.rectangle([x + 30, gy - 4, x + 36, gy], fill=NAVY)
    d.rectangle([x + w - 52, gy - 4, x + w - 46, gy], fill=NAVY)


def draw_talks(d, x, y, w, h):
    """Original sketch: two flag poles over a table, a meeting in session."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 228, 210),
                outline=INK, width=1)
    d.line([x + 34, y + 12, x + 34, y + h - 30], fill=INK, width=2)
    d.line([x + w - 34, y + 12, x + w - 34, y + h - 30], fill=INK, width=2)
    d.polygon([(x + 34, y + 12), (x + 66, y + 20), (x + 34, y + 28)],
              fill=NAVY)
    d.polygon([(x + w - 34, y + 12), (x + w - 66, y + 20), (x + w - 34, y + 28)],
              fill=RED)
    ty = y + h - 30
    d.line([x + 16, ty, x + w - 16, ty], fill=INK, width=3)
    d.line([x + 30, ty, x + 30, y + h - 8], fill=INK, width=2)
    d.line([x + w - 30, ty, x + w - 30, y + h - 8], fill=INK, width=2)
    d.ellipse([x + w // 2 - 34, ty - 34, x + w // 2 - 20, ty - 20],
              fill=INK)
    d.ellipse([x + w // 2 + 20, ty - 34, x + w // 2 + 34, ty - 20],
              fill=INK)
    d.rectangle([x + w // 2 - 6, ty - 12, x + w // 2 + 6, ty - 2],
                fill=GOLD)


def draw_mine(d, x, y, w, h):
    """Original sketch: a mine shaft cut through layered earth."""
    d.rectangle([x, y, x + w, y + h], fill=EARTH, outline=INK, width=1)
    for i, yy in enumerate((y + 22, y + 48, y + 74)):
        col = EARTH_DARK if i % 2 == 0 else (168, 132, 90)
        d.line([x, yy, x + w, yy + 6], fill=col, width=3)
    sx = x + w // 2 - 16
    d.rectangle([sx, y, sx + 32, y + h], fill=(30, 24, 18))
    d.line([sx + 8, y, sx + 8, y + h], fill=(120, 120, 120), width=2)
    d.line([sx + 24, y, sx + 24, y + h], fill=(120, 120, 120), width=2)
    for yy in range(y + 12, y + h - 6, 14):
        d.line([sx + 8, yy, sx + 24, yy], fill=(120, 120, 120), width=2)
    d.arc([x + 14, y + 4, x + 40, y + 26], start=180, end=360,
          fill=(250, 210, 60), width=4)
    d.line([x + 14, y + 15, x + 40, y + 15], fill=(250, 210, 60), width=3)
    wy = y + h - 14
    for xx in range(x + 4, x + w - 4, 16):
        d.arc([xx, wy - 5, xx + 16, wy + 5], start=180, end=360,
              fill=(90, 140, 190), width=2)


def draw_skyline(d, x, y, w, h):
    """Original sketch: a city skyline with a smoke plume."""
    d.rectangle([x, y, x + w, y + h], fill=(228, 222, 205),
                outline=INK, width=1)
    base = y + h - 12
    heights = [52, 78, 44, 66, 88, 58, 40]
    bw = w // len(heights)
    for i, hh in enumerate(heights):
        bx = x + 6 + i * bw
        d.rectangle([bx, base - hh, bx + bw - 6, base], fill=NAVY_DARK)
        for wy in range(base - hh + 8, base - 6, 12):
            for wx in (bx + 4, bx + 12):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=GOLD_LIGHT)
    d.ellipse([x + w - 62, y + 8, x + w - 34, y + 36], fill=(150, 150, 148))
    d.ellipse([x + w - 78, y + 20, x + w - 44, y + 52], fill=(170, 170, 168))
    d.ellipse([x + w - 52, y + 30, x + w - 26, y + 56], fill=(150, 150, 148))
    d.line([x, base, x + w, base], fill=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Double frame.
    d.rectangle([14, 14, W - 14, H - 14], outline=INK, width=2)
    d.rectangle([22, 22, W - 22, H - 22], outline=INK, width=1)

    # ---- Masthead ----
    name = "THE WORLD TODAY"
    nf = font(SERIF_B, 58)
    nw = d.textlength(name, font=nf)
    d.text(((W - nw) / 2, 36), name, font=nf, fill=INK)
    d.line([34, 108, W - 34, 108], fill=INK, width=2)
    d.line([34, 112, W - 34, 112], fill=INK, width=1)
    dateline = "THURSDAY, 26 NOVEMBER 2026  —  WORLD NEWS IN ONE PAGE"
    df = font(SANS_B, 16)
    dw = d.textlength(dateline, font=df)
    d.text(((W - dw) / 2, 122), dateline, font=df, fill=INK)
    d.line([34, 150, W - 34, 150], fill=INK, width=1)

    # ---- Lead story: full-width navy banner ----
    bx0, by0, bx1, by1 = 34, 162, W - 34, 452
    d.rectangle([bx0, by0, bx1, by1], fill=NAVY)
    d.rectangle([bx0, by0, bx1, by1], outline=INK, width=1)
    tx = bx0 + 20
    y = by0 + 16
    y = kicker(d, tx, y, "LEAD STORY  —  KOREAN PENINSULA", fill=GOLD_LIGHT, size=14)
    headline = "Kim Inspects Nuclear Sites, Urges Wider Tactical Nuclear Use"
    y = para(d, tx, y, headline, font(SERIF_B, 37), 600, 46, fill=(250, 248, 240))
    y += 6
    deck = ("KCNA reported on Thursday that the North Korean leader toured "
            "nuclear-material plants on 25 November and said tactical "
            "weapons should serve many missions in many domains.")
    y = para(d, tx, y, deck, font(SERIF, 16), 600, 22, fill=(225, 228, 235))
    y += 8
    d.text((tx, y), "Sources: KCNA / Yonhap / Reuters",
           font=font(SANS, 13), fill=GOLD_LIGHT)
    draw_atom(d, 868, 312)

    # ---- Section label ----
    y = 470
    d.text((34, y), "THE WORLD IN BRIEF", font=font(SANS_B, 15), fill=INK)
    d.line([212, y + 8, W - 34, y + 8], fill=INK, width=1)
    top = 500
    bottom = 836
    d.line([34, top - 6, W - 34, top - 6], fill=INK, width=1)

    cols = [
        {
            "x": 34, "w": 306,
            "kick": "MIDDLE EAST — YEMEN / SAUDI ARABIA",
            "head": "Missiles Aimed at Riyadh Shot Down; Blast Shakes Sanaa",
            "body": ("Saudi-led coalition air defences intercepted two Houthi "
                     "ballistic missiles headed for Riyadh early on Thursday, "
                     "hours after an explosion rocked Yemen's capital Sanaa "
                     "near its airport."),
            "src": "Sources: Al Jazeera / AFP",
            "art": draw_defence,
        },
        {
            "x": 359, "w": 306,
            "kick": "DIPLOMACY — U.S. / IRAN",
            "head": "Kushner Confirms Iran Meetings; Trump Keeps \u201cAll Options\u201d",
            "body": ("US envoy Jared Kushner said he has met Iranian officials "
                     "several times and that President Donald Trump keeps all "
                     "options on the table on Iran, speaking on the "
                     "MD Meets podcast."),
            "src": "Sources: Al Jazeera / Jerusalem Post",
            "art": draw_talks,
        },
        {
            "x": 684, "w": 306,
            "kick": "ASIA — INDONESIA",
            "head": "Flood in Illegal Gold Mine in West Java Kills at Least 13",
            "body": ("Heavy rain flooded a shaft at an illegal gold mine in "
                     "Bogor, West Java, on Monday. Rescuers resumed the search "
                     "on Thursday; at least 13 miners are confirmed dead."),
            "src": "Sources: Reuters / AP",
            "art": draw_mine,
        },
    ]
    for c in cols:
        x, w = c["x"], c["w"]
        y = top
        y = kicker(d, x, y, c["kick"], size=12)
        y = para(d, x, y, c["head"], font(SERIF_B, 20), w, 26)
        y += 8
        c["art"](d, x, y, w, 104)
        y += 104 + 10
        y = para(d, x, y, c["body"], font(SERIF, 14), w, 19)
        y += 6
        source_line(d, x, y, c["src"], size=12)
        assert y < bottom, "column overflow"

    d.line([349, top, 349, bottom], fill=GREY, width=1)
    d.line([674, top, 674, bottom], fill=GREY, width=1)
    d.line([34, bottom + 8, W - 34, bottom + 8], fill=INK, width=1)

    # ---- Bottom strip: Gaza ----
    y = bottom + 22
    draw_skyline(d, 34, y, 176, 118)
    tx = 228
    y = kicker(d, tx, y, "MIDDLE EAST — GAZA", size=12)
    y = para(d, tx, y, "Overnight Strikes in Gaza Kill at Least 16 in 24 Hours",
             font(SERIF_B, 22), W - 34 - tx, 28)
    y += 4
    y = para(d, tx, y,
             ("Israeli strikes across Gaza killed at least 16 Palestinians over "
              "the past 24 hours, Al Jazeera reported on Thursday, as drones, "
              "helicopters and fighter jets stepped up attacks."),
             font(SERIF, 15), W - 34 - tx, 20)
    y += 6
    source_line(d, tx, y, "Sources: Al Jazeera / Haaretz", size=12)

    # ---- Footer ----
    foot = ("All five stories were first reported on 26 November 2026.  "
            "Original illustration drawn for this page — no photographs used.")
    ff = font(SANS, 11)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 980), foot, font=ff, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
