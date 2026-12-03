#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news summary image (1024x1024 PNG).

Run: python3 draw_news.py  -> writes entry.png beside this script.
Every story below was checked against wire reporting published on
3 December 2026 (Reuters, BBC, AP and others). The picture is drawn
entirely with Pillow primitives: no photos, no downloaded artwork.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/noto/"
SERIF_B = FONT_DIR + "NotoSerif-Bold.ttf"
SANS_B = FONT_DIR + "NotoSans-Bold.ttf"
SANS_R = FONT_DIR + "NotoSans-Regular.ttf"

NAVY = (20, 33, 61)
GOLD = (233, 196, 106)
PAPER = (246, 241, 231)
INK = (24, 24, 24)
GREY = (96, 96, 96)
WHITE = (255, 255, 255)

STORIES = [
    {
        "region": "ASIA",
        "color": (192, 57, 43),
        "headline": "Kim meets Xi in Beijing",
        "summary": "First state visit to China in 15 years; the two leaders pledge closer ties.",
        "glyph": "star",
    },
    {
        "region": "EUROPE",
        "color": (46, 95, 163),
        "headline": "Russian strikes kill 25 in Ukraine",
        "summary": "German embassy in Kyiv damaged in the attacks, officials say.",
        "glyph": "burst",
    },
    {
        "region": "AFRICA",
        "color": (217, 123, 41),
        "headline": "224 feared dead off Mauritania",
        "summary": "A migrant boat sinks in the Atlantic; the toll is still being counted.",
        "glyph": "waves",
    },
    {
        "region": "NORTH AMERICA",
        "color": (27, 127, 122),
        "headline": "Deadly storm floods Los Angeles",
        "summary": "At least one person dead; a state of emergency is declared.",
        "glyph": "drop",
    },
    {
        "region": "TECH",
        "color": (108, 74, 176),
        "headline": "Nvidia chief grilled in Congress",
        "summary": "Lawmakers press Huang on how AI chips reached China.",
        "glyph": "chip",
    },
    {
        "region": "WASHINGTON",
        "color": (47, 107, 58),
        "headline": "Trump seeks $1.5tn defence budget",
        "summary": "President urges Congress to approve the record spending plan.",
        "glyph": "dome",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_glyph(draw, kind, cx, cy, r, color):
    """A small abstract mark for a story card, drawn from primitives."""
    if kind == "star":
        import math

        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=color)
    elif kind == "burst":
        import math

        for i in range(8):
            ang = i * math.pi / 4
            x1 = cx + r * 0.45 * math.cos(ang)
            y1 = cy + r * 0.45 * math.sin(ang)
            x2 = cx + r * math.cos(ang)
            y2 = cy + r * math.sin(ang)
            draw.line([(x1, y1), (x2, y2)], fill=color, width=7)
        draw.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], fill=color)
    elif kind == "waves":
        for j, dy in enumerate((-14, 0, 14)):
            pts = []
            for x in range(cx - r, cx + r + 1, 6):
                y = cy + dy + 5 * (1 if (x // 12) % 2 == 0 else -1)
                pts.append((x, y))
            draw.line(pts, fill=color, width=6, joint="curve")
    elif kind == "drop":
        draw.ellipse([cx - r * 0.62, cy - r * 0.25, cx + r * 0.62, cy + r], fill=color)
        draw.polygon([(cx, cy - r), (cx - r * 0.62, cy), (cx + r * 0.62, cy)], fill=color)
    elif kind == "chip":
        s = r * 0.62
        draw.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=8, outline=color, width=6)
        draw.rectangle([cx - s * 0.45, cy - s * 0.45, cx + s * 0.45, cy + s * 0.45], fill=color)
        for i in (-1, 0, 1):
            off = i * s * 0.55
            draw.line([(cx + off, cy - s - 12), (cx + off, cy - s)], fill=color, width=5)
            draw.line([(cx + off, cy + s), (cx + off, cy + s + 12)], fill=color, width=5)
            draw.line([(cx - s - 12, cy + off), (cx - s, cy + off)], fill=color, width=5)
            draw.line([(cx + s, cy + off), (cx + s + 12, cy + off)], fill=color, width=5)
    elif kind == "dome":
        draw.arc([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], start=180, end=360, fill=color, width=7)
        draw.line([(cx - r, cy + r * 0.35), (cx + r, cy + r * 0.35)], fill=color, width=7)
        draw.line([(cx - r * 0.7, cy + r * 0.75), (cx + r * 0.7, cy + r * 0.75)], fill=color, width=7)
        draw.line([(cx, cy - r - 6), (cx, cy - r * 0.7)], fill=color, width=6)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 170], fill=NAVY)
    d.rectangle([0, 170, W, 176], fill=GOLD)
    kicker = font(SANS_B, 22)
    title = font(SERIF_B, 74)
    date_f = font(SANS_B, 33)
    d.text((28, 16), "THE WORLD IN ONE PICTURE", font=kicker, fill=GOLD)
    d.text((28, 44), "WORLD NEWS", font=title, fill=WHITE)
    d.text((28, 122), "THURSDAY  ·  3 DECEMBER 2026", font=date_f, fill=GOLD)
    # small globe mark, top right of the header
    gx, gy, gr = 940, 84, 46
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=4)
    d.ellipse([gx - gr * 0.45, gy - gr, gx + gr * 0.45, gy + gr], outline=GOLD, width=3)
    d.line([(gx - gr, gy), (gx + gr, gy)], fill=GOLD, width=3)
    d.arc([gx - gr, gy - gr * 0.45, gx + gr, gy + gr * 0.45], start=0, end=360, fill=GOLD, width=3)

    # ---- story cards: 2 columns x 3 rows ----
    margin, gap = 28, 20
    card_w = (W - 2 * margin - gap) // 2
    card_h = 246
    top = 192
    tag_f = font(SANS_B, 21)
    head_f = font(SANS_B, 31)
    body_f = font(SANS_R, 23)

    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (card_w + gap)
        y0 = top + row * (card_h + gap)
        x1, y1 = x0 + card_w, y0 + card_h
        d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=WHITE)
        d.rounded_rectangle([x0, y0, x0 + 10, y1], radius=5, fill=s["color"])
        pad = 26
        tx = x0 + pad
        d.text((tx, y0 + 16), s["region"], font=tag_f, fill=s["color"])
        draw_glyph(d, s["glyph"], x1 - 52, y0 + 44, 26, s["color"])
        head_lines = wrap(d, s["headline"], head_f, card_w - pad - 92)
        y = y0 + 48
        for line in head_lines[:2]:
            d.text((tx, y), line, font=head_f, fill=INK)
            y += 38
        body_lines = wrap(d, s["summary"], body_f, card_w - pad - 16)
        y += 10
        for line in body_lines[:2]:
            d.text((tx, y), line, font=body_f, fill=(64, 64, 64))
            y += 30

    # ---- footer ----
    foot = font(SANS_R, 20)
    msg = "Compiled from wire reports  ·  Reuters  ·  BBC  ·  AP  —  3 December 2026"
    fw = d.textlength(msg, font=foot)
    d.text(((W - fw) / 2, 988), msg, font=foot, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({W}x{H})")


if __name__ == "__main__":
    main()
