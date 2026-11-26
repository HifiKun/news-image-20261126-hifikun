#!/usr/bin/env python3
"""Draw the front page for Thursday 26 November 2026.

A newspaper front page, 1024x1024, drawn from scratch with Pillow:
masthead, one lead story, six picture stories and a briefs strip.
All facts are the day's reported news of 26 November 2026.
Run: python3 draw_news.py  ->  entry.png
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (90, 86, 78)
ORANGE = (214, 96, 20)
TEAL = (14, 110, 110)
GOLD = (176, 132, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped paragraph; returns y just below last line."""
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def pic_tariff(d, x, y, w, h):
    """Rising tariff bars over a globe arc."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    d.arc([x + 8, y + h - 70, x + w - 8, y + h + 70], 180, 360, fill=BLUE, width=5)
    bars = [(0.12, 0.35), (0.32, 0.55), (0.52, 0.45), (0.72, 0.8)]
    for fx, fh in bars:
        bx = x + int(w * fx)
        bh = int(h * fh)
        d.rectangle([bx, y + h - 18 - bh, bx + 34, y + h - 18], fill=RED)
    d.text((x + w - 96, y + 10), "+TARIFF", font=font(SANS_B, 18), fill=RED)
    d.text((x + 12, y + 8), "14 PARTNERS", font=font(SANS_B, 20), fill=BLUE)


def pic_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 200))
    cx, base = x + w // 2, y + h - 8
    d.polygon([(cx - 52, base), (cx - 30, base - 62), (cx - 8, base - 26),
               (cx + 6, base - 78), (cx + 26, base - 34), (cx + 52, base)],
              fill=ORANGE)
    d.polygon([(cx - 26, base), (cx - 10, base - 38), (cx + 4, base - 14),
               (cx + 12, base - 46), (cx + 28, base)], fill=(232, 40, 20))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(60, 50, 44))


def pic_sea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(208, 226, 240))
    d.rectangle([x + 30, y + 34, x + w - 90, y + 62], fill=(70, 70, 74))
    d.rectangle([x + 52, y + 16, x + 66, y + 34], fill=(70, 70, 74))
    d.rectangle([x + 96, y + 16, x + 110, y + 34], fill=(70, 70, 74))
    for i, wy in enumerate((y + h - 34, y + h - 22, y + h - 12)):
        d.arc([x + 6 + i * 8, wy - 8, x + w - 6 - i * 8, wy + 12], 180, 360,
              fill=BLUE, width=4)
    d.polygon([(x + w - 46, y + 8), (x + w - 20, y + 26), (x + w - 46, y + 30)],
              fill=RED)


def pic_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 58))
    for i in range(3):
        sx = x + 18 + i * 62
        sy = y + 22 + i * 16
        d.line([(sx, sy + 44), (sx + 74, sy)], fill=(255, 214, 90), width=5)
        d.polygon([(sx + 74, sy), (sx + 58, sy - 6), (sx + 58, sy + 6)],
                  fill=(255, 214, 90))
        d.ellipse([sx - 8, sy + 28, sx + 8, sy + 44], fill=(255, 120, 40))


def pic_virus(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 240, 228))
    cx, cy, r = x + w // 2, y + h // 2 + 4, 26
    for k in range(10):
        import math
        a = k * 36 * math.pi / 180
        d.line([(cx + int(26 * math.cos(a)), cy + int(26 * math.sin(a))),
                (cx + int(40 * math.cos(a)), cy + int(40 * math.sin(a)))],
               fill=TEAL, width=4)
        d.ellipse([cx + int(40 * math.cos(a)) - 4, cy + int(40 * math.sin(a)) - 4,
                   cx + int(40 * math.cos(a)) + 4, cy + int(40 * math.sin(a)) + 4],
                  fill=TEAL)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(24, 130, 90))
    d.ellipse([cx - 12, cy - 8, cx - 2, cy + 2], fill=(180, 230, 200))
    d.ellipse([cx + 4, cy + 6, cx + 12, cy + 14], fill=(180, 230, 200))


def pic_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    d.ellipse([x + 10, y + 8, x + w - 10, y + h - 8], outline=(120, 160, 220),
              width=3)
    d.ellipse([x + 22, y + 26, x + w - 22, y + h - 26], outline=(90, 130, 200),
              width=2)
    import random
    rnd = random.Random(26)
    for _ in range(46):
        px, py = x + rnd.randint(4, w - 4), y + rnd.randint(4, h - 4)
        d.ellipse([px, py, px + 3, py + 3], fill=(255, 255, 255))
    d.ellipse([x + w // 2 - 12, y + h // 2 - 12, x + w // 2 + 12, y + h // 2 + 12],
              fill=(200, 210, 230))
    d.text((x + 10, y + h - 28), "1,000,000", font=font(SANS_B, 18),
           fill=(255, 255, 255))


def pic_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 48, 110))
    import math
    cx, cy = x + w // 2, y + h // 2
    for k in range(12):
        a = k * 30 * math.pi / 180
        sx, sy = cx + int(34 * math.cos(a)), cy + int(34 * math.sin(a))
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 214, 90))
    d.text((cx - 13, cy - 20), "€", font=font(SANS_B, 34), fill=(255, 255, 255))


def card(d, x, y, w, h, kicker, kcolor, headline, summary, pic):
    d.rectangle([x, y, x + w, y + h], outline=(200, 192, 172), width=1)
    pic(d, x + 1, y + 1, w - 2, 92)
    tx = x + 12
    ty = y + 102
    d.text((tx, ty), kicker, font=font(SANS_B, 15), fill=kcolor)
    ty += 22
    ty = para(d, tx, ty, headline, font(SERIF_B, 19), w - 24, leading=23)
    para(d, tx, ty + 2, summary, font(SANS, 14), w - 24, fill=GREY, leading=18)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    rx = W - mx

    # Masthead
    mast = font(SERIF_B, 96)
    d.text((W // 2, 18), "THE WORLD", font=mast, fill=INK, anchor="ma")
    d.text((W // 2, 122), "THURSDAY 26 NOVEMBER 2026  •  ONE DAY, IN ONE PICTURE",
           font=font(SANS_B, 19), fill=RED, anchor="ma")
    rule(d, mx, rx, 152, width=3)
    rule(d, mx, rx, 157, width=1)

    # Lead story: US tariffs
    ly = 172
    d.text((mx, ly), "TRADE  •  WASHINGTON", font=font(SANS_B, 17), fill=RED)
    ly += 26
    ly = para(d, mx, ly, "US proposes new tariffs on 14 trading partners",
              font(SERIF_B, 40), 520, leading=46)
    ly = para(d, mx, ly + 6,
              "Duties aimed at China, the EU, Japan, India and 10 others "
              "over excess factory capacity — a new confrontation that "
              "trading partners vow to answer.",
              font(SERIF, 20), 520, fill=(40, 40, 40), leading=26)
    pic_tariff(d, 592, 172, 396, 216)
    d.text((592, 396), "USTR proposal, reported Wednesday",
           font=font(SANS, 14), fill=GREY)
    rule(d, mx, rx, 424, width=2)

    # Six picture stories, 3 across x 2 rows
    cw, ch, gap = 304, 212, 16
    gy = 436
    stories = [
        ("CAIRO  •  DISASTER", RED, "Tanker fire kills at least 31 on Cairo ring road",
         "A fuel tanker overturned and burned in Giza; 21 more hurt.", pic_fire),
        ("RED SEA  •  WAR", RED, "Houthis strike Saudi ports; refinery damaged",
         "Attacks widen the Gulf war as Riyadh counts the cost.", pic_sea),
        ("UKRAINE  •  WAR", RED, "Kyiv hit by ballistic missiles; airbase struck",
         "Russia and Ukraine trade strikes as talks stall.", pic_missile),
        ("HEALTH  •  DR CONGO", TEAL, "Ebola cases in DR Congo pass 12,000",
         "The worst outbreak on record keeps spreading east.", pic_virus),
        ("SPACE  •  WASHINGTON", BLUE, "FCC clears SpaceX plan for a million satellites",
         "Approval for orbital data centres — the largest ever.", pic_space),
        ("EUROPE  •  BRUSSELS", BLUE, "EU leaders haggle over a €2 trillion budget",
         "The long-term budget and more Ukraine aid on the table.", pic_eu),
    ]
    for i, (kick, kc, head, summ, pic) in enumerate(stories):
        cx = mx + (i % 3) * (cw + gap)
        cy = gy + (i // 3) * (ch + gap)
        card(d, cx, cy, cw, ch, kick, kc, head, summ, pic)

    # Briefs strip
    by = gy + 2 * ch + gap + 14
    rule(d, mx, rx, by, width=2)
    d.text((mx, by + 10), "IN BRIEF", font=font(SANS_B, 17), fill=RED)
    briefs = [
        "Netanyahu judges urge dropping the bribery charge.",
        "Solomon Islands names Australia top security partner.",
        "S. Africa court throws out Ramaphosa impeachment report.",
        "N. Korea signals nuclear growth; China probes Shanghai chief.",
    ]
    yy = by + 38
    for i, b in enumerate(briefs):
        bx = mx + (i % 2) * 484
        byy = yy + (i // 2) * 26
        d.text((bx, byy), "▪  " + b, font=font(SANS, 14), fill=(40, 40, 40))
    rule(d, mx, rx, yy + 58, width=1)
    d.text((W // 2, yy + 66),
           "Drawn for this front page  •  As reported by Reuters, AP, Al Jazeera, Euronews — 26 November 2026",
           font=font(SANS, 13), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
