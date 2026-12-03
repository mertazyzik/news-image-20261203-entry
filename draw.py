#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page, 1024x1024 PNG.

Deterministic: fixed text, fixed layout, no randomness, no network,
no timestamps. Run: python3 draw.py  -> writes entry.png beside this file.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 18, 18)
PAPER = (250, 247, 238)
MUTED = (90, 86, 78)
ACCENT = (148, 24, 24)
PANEL = (232, 226, 212)
SMOKE = (120, 116, 108)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, width, text, fnt, fill=INK, leading=None):
    return para(draw, x, y, width, text, fnt, fill=fill, leading=leading)


def kicker(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=ACCENT)
    return y + int(fnt.size * 1.5)


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=INK, width=width)


def draw_skyline(draw, x0, y0, x1, y1):
    """Stylised city skyline at dusk with smoke columns and one blast."""
    draw.rectangle([x0, y0, x1, y1], fill=(38, 40, 52))
    # windows
    import random
    rnd = random.Random(20261203)
    bw = 46
    bx = x0 + 14
    tops = []
    while bx + bw < x1 - 10:
        top = y1 - rnd.randint(70, 150)
        tops.append((bx, top, bx + bw))
        draw.rectangle([bx, top, bx + bw, y1], fill=(22, 23, 32))
        bx += bw + 12
    for (bx0, top, bx1) in tops:
        for wy in range(top + 12, y1 - 10, 18):
            for wx in range(bx0 + 8, bx1 - 8, 14):
                if rnd.random() < 0.55:
                    draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(232, 196, 90))
    # blast star over the tallest block
    cx = (tops[3][0] + tops[3][2]) // 2 if len(tops) > 3 else (x0 + x1) // 2
    cy = y0 + 42
    for r, col in [(46, (232, 120, 40)), (30, (250, 180, 60)), (16, (255, 230, 140))]:
        pts = []
        for i in range(16):
            ang = 3.14159 * i / 8
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * __import__("math").cos(ang),
                        cy + rr * __import__("math").sin(ang)))
        draw.polygon(pts, fill=col)
    # smoke: small rising puffs from two rooftops, seeded and deterministic
    for sx, sy in [(x0 + 108, y1 - 104), (x1 - 150, y1 - 118)]:
        for i in range(6):
            px = sx + i * 7 - 10
            py = sy - i * 10
            r = 8 + (i % 3) * 3
            col = (150, 146, 138) if i % 2 else (128, 124, 116)
            draw.ellipse([px - r, py - r, px + r, py + r], fill=col)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    R = W - M

    # ---- Masthead ----
    f_mast = font(SERIF_B, 62)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 18), title, font=f_mast, fill=INK)
    f_date = font(SANS_B, 25)
    date = "T H U R S D A Y ,  3  D E C E M B E R  2 0 2 6"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 92), date, font=f_date, fill=ACCENT)
    rule(d, M, 132, R, 3)
    rule(d, M, 138, R, 1)

    # ---- Lead story (left, ~58% width) ----
    LX, LW = M, 560
    y = 156
    y = kicker(d, LX, y, "UKRAINE  —  LEAD STORY", font(SANS_B, 20))
    y = headline(d, LX, y, LW,
                 "Russian strikes kill at least 25 across Ukraine",
                 font(SERIF_B, 47), leading=54)
    y += 6
    y = para(d, LX, y, LW,
             "Missiles hit Kyiv and Kharkiv in a day of attacks; the German "
             "embassy is damaged as the US warns the war risks spreading.",
             font(SERIF, 24), fill=MUTED, leading=30)
    y += 10
    draw_skyline(d, LX, y, LX + LW, y + 168)
    y += 168 + 12
    y = para(d, LX, y, LW,
             "A cruise missile struck a bus station in Kharkiv at rush hour, "
             "killing six. A drone attack on Kyiv killed at least ten and "
             "wounded 50. Poland presses NATO on missile defence after "
             "reports of Russian missiles landing on its soil.",
             font(SERIF, 21), leading=28)
    lead_bottom = y

    # ---- Right column (two stories) ----
    RX, RW = 640, R - 640
    y = 156
    y = kicker(d, RX, y, "UNITED STATES", font(SANS_B, 20))
    y = headline(d, RX, y, RW,
                 "Senate passes Epstein files bill unanimously",
                 font(SERIF_B, 33), leading=39)
    y += 4
    y = para(d, RX, y, RW,
             "The Epstein Files Transparency Act II clears Congress a day "
             "after the House voted 419–4. The bill now goes to President "
             "Trump.",
             font(SERIF, 21), leading=28)
    y += 14
    rule(d, RX, y, R, 1)
    y += 14
    y = kicker(d, RX, y, "TECHNOLOGY", font(SANS_B, 20))
    y = headline(d, RX, y, RW,
                 "Nvidia chief faces Senate over chips reaching China",
                 font(SERIF_B, 33), leading=39)
    y += 4
    y = para(d, RX, y, RW,
             "Jensen Huang testifies in public today after admitting in "
             "closed-door House testimony that Nvidia chips were diverted "
             "to China despite export curbs.",
             font(SERIF, 21), leading=28)
    right_bottom = y

    # ---- Divider above bottom band ----
    band_y = max(lead_bottom, right_bottom) + 16
    rule(d, M, band_y, R, 2)

    # ---- Bottom band: four stories ----
    col_w = (R - M - 3 * 24) // 4
    stories = [
        ("MIDDLE EAST",
         "Houthi missile debris wounds four in Riyadh",
         "Saudi defences intercepted the missile over the capital; falling "
         "debris hit an office tower."),
        ("AFRICA",
         "More than 100 feared dead as migrant boat sinks",
         "The boat was travelling from Senegal to Mauritania when it went "
         "down, survivors tell the IOM."),
        ("ASIA",
         "Kim in Beijing as Xi pledges firm support",
         "North Korea's leader makes a full state visit; Kim calls ties "
         "with China his first strategic task."),
        ("ASIA",
         "Nepal flood toll nearly doubles to 5,366",
         "Thousands missing from August's floods are declared dead as the "
         "count is revised sharply up."),
    ]
    y = band_y + 16
    for i, (kick, head, body) in enumerate(stories):
        x = M + i * (col_w + 24)
        yy = kicker(d, x, y, kick, font(SANS_B, 17))
        yy = headline(d, x, yy, col_w, head, font(SERIF_B, 25), leading=30)
        yy += 4
        para(d, x, yy, col_w, body, font(SERIF, 18), leading=24)
        if i < 3:
            d.line([(x + col_w + 12, y), (x + col_w + 12, band_y + 210)],
                   fill=(200, 194, 180), width=1)

    # ---- Footer ticker ----
    fy = 936
    rule(d, M, fy, R, 2)
    f_foot = font(SANS_B, 18)
    tick = ("ALSO TODAY  •  MLB lockout begins  •  'Slopaganda' is Oxford's "
            "Word of the Year  •  Bad Bunny tops Wrapped")
    ty = fy + 12
    for line in wrap(d, tick, f_foot, R - M):
        d.text((M, ty), line, font=f_foot, fill=INK)
        ty += 26
    f_small = font(SANS, 16)
    d.text((M, 992), "3 December 2026  •  The World in One Day",
           font=f_small, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
