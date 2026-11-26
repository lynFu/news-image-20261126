#!/usr/bin/env python3
"""Front page for Thursday, 26 November 2026, drawn by Pillow.

One 1024x1024 newspaper page: masthead and date, a dark lead
panel, four story cards in a grid, a source line under each story,
and a footer. Pillow plus the standard library only, DejaVu fonts
from the system. Deterministic: no network, no clock, no random
numbers, so two runs produce byte-identical PNG output.

Run:  python3 draw.py    # writes entry.png beside this file
"""

from PIL import Image, ImageDraw, ImageFont

W = 1024
PAD = 36

BG = (246, 241, 230)
FG = (26, 26, 24)
NAVY = (29, 53, 87)
PALE = (214, 224, 238)
GILT = (201, 162, 39)
RUST = (158, 32, 32)
CARD = (255, 255, 255)
EDGE = (198, 188, 168)
GREY = (96, 90, 78)
BODY = (58, 54, 48)
TEAL = (14, 116, 144)
WINE = (159, 18, 57)
OCHRE = (180, 83, 9)
LEAF = (54, 83, 20)

FONTDIR = "/usr/share/fonts/truetype/dejavu"
SERIF = FONTDIR + "/DejaVuSerif.ttf"
SERIFB = FONTDIR + "/DejaVuSerif-Bold.ttf"
SANS = FONTDIR + "/DejaVuSans.ttf"
SANSB = FONTDIR + "/DejaVuSans-Bold.ttf"


def face(path, size):
    return ImageFont.truetype(path, size)


def fit(d, text, fnt, width, limit):
    """Wrap text to width, keeping at most limit lines (ellipsis if cut)."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        nxt = word if cur == "" else cur + " " + word
        if d.textlength(nxt, font=fnt) <= width:
            cur = nxt
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if len(lines) > limit:
        lines = lines[:limit]
        while d.textlength(lines[-1] + " ...", font=fnt) > width:
            lines[-1] = lines[-1].rsplit(" ", 1)[0]
        lines[-1] += " ..."
    return lines


def block(d, lines, fnt, x, y, color, leading):
    """Draw stacked lines; return the y below the last one."""
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += fnt.size + leading
    return y


def icon_atom(d, cx, cy, s, color):
    """Atom: a nucleus dot with three tilted orbit ellipses."""
    import math
    r = s // 2
    for ang in (0, 60, 120):
        pts = []
        for t in range(0, 361, 6):
            a = math.radians(t)
            x = cx + r * math.cos(a) * math.cos(math.radians(ang)) \
                - r * 0.38 * math.sin(a) * math.sin(math.radians(ang))
            y = cy + r * math.cos(a) * math.sin(math.radians(ang)) \
                + r * 0.38 * math.sin(a) * math.cos(math.radians(ang))
            pts.append((x, y))
        d.line(pts, fill=color, width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)


def icon_shield(d, cx, cy, s, color):
    """Shield with a check: a defensive intercept."""
    w, h = s // 2, s * 2 // 3
    top = cy - h // 2
    pts = [(cx - w // 2, top), (cx + w // 2, top),
           (cx + w // 2, cy + h // 6), (cx, cy + h // 2),
           (cx - w // 2, cy + h // 6)]
    d.polygon(pts, outline=color, width=4)
    d.line([(cx - w // 4, cy), (cx - w // 12, cy + h // 6),
            (cx + w // 4, cy - h // 6)], fill=color, width=4)


def icon_scroll(d, cx, cy, s, color):
    """A document with a seal: talks and diplomacy."""
    w, h = s // 2, s * 2 // 3
    d.rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
                outline=color, width=4)
    for frac in (0.28, 0.45, 0.62):
        yy = cy - h // 2 + int(h * frac)
        d.line([(cx - w // 2 + 8, yy), (cx + w // 2 - 8, yy)],
               fill=color, width=3)
    r = s // 6
    sx, sy = cx + w // 2 - r, cy + h // 2 - r
    d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=color, width=3)
    d.ellipse([sx - r // 2, sy - r // 2, sx + r // 2, sy + r // 2],
              fill=color)


def icon_lantern(d, cx, cy, s, color):
    """A miner's lantern: a rescue lamp in the dark."""
    w, h = s // 3, s // 2
    d.arc([cx - w // 2, cy - h // 2 - 8, cx + w // 2, cy + h // 2 - 8],
          180, 360, fill=color, width=4)
    d.line([(cx, cy - h // 2 - 8), (cx, cy - h // 2 - 16)],
           fill=color, width=4)
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2,
                         cy + h // 2], radius=8, outline=color, width=4)
    d.ellipse([cx - 8, cy - 6, cx + 8, cy + 10], fill=color)
    d.line([(cx - w // 2, cy + h // 2 + 8), (cx + w // 2, cy + h // 2 + 8)],
           fill=color, width=4)


def icon_burst(d, cx, cy, s, color):
    """Blast star: eight spikes around a centre dot."""
    import math
    for i in range(8):
        ang = math.radians(i * 45)
        dx, dy = math.cos(ang), math.sin(ang)
        d.line([(cx + dx * s // 4, cy + dy * s // 4),
                (cx + dx * s // 2, cy + dy * s // 2)],
               fill=color, width=4)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)


LEAD = {
    "kicker": "NORTH KOREA  \u00b7  NUCLEAR",
    "head": "Kim widens tactical nukes",
    "deck": ("Kim Jong Un inspects nuclear-material production sites "
             "and tells officials to deploy tactical nuclear weapons "
             "across more missions, state media reports."),
    "sources": "Sources: KCNA, Yonhap, Reuters",
    "icon": icon_atom,
}

CARDS = [
    {
        "kicker": "MIDDLE EAST  \u00b7  SAUDI ARABIA",
        "color": RUST,
        "head": "Missiles aimed at Riyadh shot down",
        "deck": ("Two Houthi missiles aimed at Riyadh are intercepted; "
                 "a blast rocks Sanaa, and a tanker reports an "
                 "explosion off Dubai."),
        "sources": "Sources: Al Jazeera, AFP, Times Now",
        "icon": icon_shield,
    },
    {
        "kicker": "UNITED STATES  \u00b7  IRAN",
        "color": TEAL,
        "head": "Kushner confirms secret talks with Iran",
        "deck": ("Envoy Jared Kushner says he met Iranian officials "
                 "several times and that Trump keeps \u2018all options "
                 "on the table\u2019 on Iran."),
        "sources": "Sources: Al Jazeera, Jerusalem Post, Geo TV",
        "icon": icon_scroll,
    },
    {
        "kicker": "INDONESIA  \u00b7  DISASTER",
        "color": OCHRE,
        "head": "Mine toll climbs as search goes on",
        "deck": ("Floods swamp an illegal gold mine in West Java, "
                 "killing at least 13; the search goes on for miners "
                 "still trapped."),
        "sources": "Sources: Reuters, AP, CNA",
        "icon": icon_lantern,
    },
    {
        "kicker": "GAZA  \u00b7  CONFLICT",
        "color": WINE,
        "head": "Overnight strikes kill 16 in Gaza",
        "deck": ("Israeli strikes kill at least 16 across Gaza in 24 "
                 "hours, including a Hamas education official and "
                 "his wife."),
        "sources": "Sources: Al Jazeera, Haaretz, Ynet",
        "icon": icon_burst,
    },
]


def page():
    img = Image.new("RGB", (W, W), BG)
    d = ImageDraw.Draw(img)

    mast = face(SERIFB, 62)
    datef = face(SANSB, 25)
    kickf = face(SANSB, 19)
    leadh = face(SERIFB, 46)
    leadd = face(SERIF, 24)
    headf = face(SERIFB, 28)
    deckf = face(SERIF, 20)
    srcf = face(SANS, 15)
    footf = face(SANS, 16)

    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 26), title, font=mast, fill=FG)
    d.line([(PAD, 104), (W - PAD, 104)], fill=FG, width=3)
    dateline = "THURSDAY,  26 NOVEMBER 2026"
    dw = d.textlength(dateline, font=datef)
    d.text(((W - dw) / 2, 116), dateline, font=datef, fill=RUST)
    d.line([(PAD, 152), (W - PAD, 152)], fill=EDGE, width=1)

    # Lead story on a dark panel.
    x0, y0, x1, y1 = PAD, 168, W - PAD, 424
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=NAVY)
    lx, ly = x0 + 28, y0 + 22
    d.text((lx, ly), LEAD["kicker"], font=kickf, fill=GILT)
    y = block(d, fit(d, LEAD["head"], leadh, 700, 1), leadh,
              lx, ly + 34, (255, 255, 255), 4)
    y = block(d, fit(d, LEAD["deck"], leadd, 700, 3), leadd,
              lx, y + 8, PALE, 6)
    d.text((lx, y1 - 34), LEAD["sources"], font=srcf, fill=(176, 192, 212))
    LEAD["icon"](d, x1 - 116, y0 + 132, 148, PALE)

    # Four cards, two by two.
    gap = 20
    cw = (W - 2 * PAD - gap) // 2
    ch = 228
    top = 444
    for n, card in enumerate(CARDS):
        row, col = divmod(n, 2)
        cx0 = PAD + col * (cw + gap)
        cy0 = top + row * (ch + gap)
        cx1, cy1 = cx0 + cw, cy0 + ch
        d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=10,
                            fill=CARD, outline=EDGE, width=1)
        px, py = cx0 + 22, cy0 + 18
        d.text((px, py), card["kicker"], font=kickf, fill=card["color"])
        card["icon"](d, cx1 - 52, cy0 + 52, 72, card["color"])
        y = block(d, fit(d, card["head"], headf, cw - 44 - 78, 2), headf,
                  px, py + 30, FG, 2)
        block(d, fit(d, card["deck"], deckf, cw - 44, 3), deckf,
              px, y + 6, BODY, 4)
        d.text((px, cy1 - 30), card["sources"], font=srcf, fill=GREY)

    # Footer.
    d.line([(PAD, 940), (W - PAD, 940)], fill=EDGE, width=1)
    foot = ("All five stories happened, or were first reported, "
            "on 26 November 2026.")
    fw = d.textlength(foot, font=footf)
    d.text(((W - fw) / 2, 954), foot, font=footf, fill=GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png (%dx%d)" % img.size)


if __name__ == "__main__":
    page()
