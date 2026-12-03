#!/usr/bin/env python3
"""Generate entry.png for make.fun news-image-20261203.

Broadsheet-style 1024x1024 image: masthead, navy date band, one lead story,
a 2x2 grid of four more stories, a closing strip for the sixth, footer.
All six stories happened or were first reported on 3 December 2026.
Deterministic: identical pixels on every run, no timestamps in the PNG.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
NAVY = (22, 38, 77)
INK = (28, 28, 28)
MUTED = (90, 90, 82)
RULE = (216, 210, 196)
RED = (163, 51, 39)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with textlength."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, lh, fill=INK):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def pictogram(draw, kind, x, y, s, color=NAVY):
    """Small fresh line pictogram, s x s box at (x, y)."""
    w = 3
    if kind == "document":
        # sheet of paper with folded corner, text lines, seal
        draw.rectangle([x + s * 0.18, y + s * 0.08, x + s * 0.82, y + s * 0.92],
                       outline=color, width=w)
        draw.line([x + s * 0.66, y + s * 0.08, x + s * 0.82, y + s * 0.24],
                  fill=color, width=w)
        draw.line([x + s * 0.66, y + s * 0.24, x + s * 0.66, y + s * 0.08],
                  fill=color, width=w)
        for i, yy in enumerate((0.30, 0.44, 0.58)):
            draw.line([x + s * 0.30, y + s * yy, x + s * 0.70, y + s * yy],
                      fill=color, width=w)
        draw.ellipse([x + s * 0.60, y + s * 0.68, x + s * 0.78, y + s * 0.86],
                     outline=color, width=w)
    elif kind == "train":
        # front of a train on rails
        draw.rectangle([x + s * 0.16, y + s * 0.14, x + s * 0.84, y + s * 0.66],
                       outline=color, width=w)
        draw.rectangle([x + s * 0.26, y + s * 0.26, x + s * 0.46, y + s * 0.44],
                       outline=color, width=2)
        draw.rectangle([x + s * 0.54, y + s * 0.26, x + s * 0.74, y + s * 0.44],
                       outline=color, width=2)
        draw.ellipse([x + s * 0.26, y + s * 0.66, x + s * 0.40, y + s * 0.80],
                     outline=color, width=w)
        draw.ellipse([x + s * 0.60, y + s * 0.66, x + s * 0.74, y + s * 0.80],
                     outline=color, width=w)
        draw.line([x + s * 0.08, y + s * 0.88, x + s * 0.92, y + s * 0.88],
                  fill=color, width=w)
    elif kind == "shield":
        # shield outline with a dollar sign
        pts = [(x + s * 0.50, y + s * 0.08), (x + s * 0.86, y + s * 0.20),
               (x + s * 0.86, y + s * 0.55), (x + s * 0.50, y + s * 0.92),
               (x + s * 0.14, y + s * 0.55), (x + s * 0.14, y + s * 0.20)]
        draw.line(pts + [pts[0]], fill=color, width=w, joint="curve")
        f = font(SERIF_B, int(s * 0.44))
        draw.text((x + s * 0.50, y + s * 0.46), "$", font=f, fill=color,
                  anchor="mm")
    elif kind == "hospital":
        # medical cross inside a square
        draw.rectangle([x + s * 0.10, y + s * 0.10, x + s * 0.90, y + s * 0.90],
                       outline=color, width=w)
        draw.rectangle([x + s * 0.42, y + s * 0.26, x + s * 0.58, y + s * 0.74],
                       fill=color)
        draw.rectangle([x + s * 0.26, y + s * 0.42, x + s * 0.74, y + s * 0.58],
                       fill=color)
    elif kind == "globe":
        # globe with meridians
        cx, cy, r = x + s * 0.50, y + s * 0.50, s * 0.38
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)
        draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r],
                     outline=color, width=2)
        draw.line([cx - r, cy, cx + r, cy], fill=color, width=2)
        draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
                 start=200, end=340, fill=color, width=2)
    elif kind == "ballot":
        # ballot box with a paper slip tucked into its slot (no floating gap)
        draw.rectangle([x + s * 0.30, y + s * 0.10, x + s * 0.58, y + s * 0.44],
                       outline=color, width=2)
        draw.line([x + s * 0.38, y + s * 0.18, x + s * 0.50, y + s * 0.18],
                  fill=color, width=2)
        draw.line([x + s * 0.38, y + s * 0.26, x + s * 0.50, y + s * 0.26],
                  fill=color, width=2)
        draw.rectangle([x + s * 0.14, y + s * 0.44, x + s * 0.86, y + s * 0.88],
                       outline=color, width=w)
        draw.line([x + s * 0.42, y + s * 0.44, x + s * 0.58, y + s * 0.44],
                  fill=color, width=w)
        draw.line([x + s * 0.38, y + s * 0.68, x + s * 0.48, y + s * 0.78],
                  fill=color, width=w)
        draw.line([x + s * 0.48, y + s * 0.78, x + s * 0.66, y + s * 0.56],
                  fill=color, width=w)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    right = W - mx
    cw = right - mx  # 952

    # ---- masthead ----
    f_title = font(SERIF_B, 46)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 26), title, font=f_title, fill=NAVY)
    f_tag = font(SANS_B, 15)
    tag = "S I X   S T O R I E S   T H A T   D E F I N E D   T H E   D A Y"
    tw = d.textlength(tag, font=f_tag)
    d.text(((W - tw) / 2, 88), tag, font=f_tag, fill=RED)
    d.line([mx, 118, right, 118], fill=RULE, width=2)

    # ---- navy date band ----
    d.rectangle([mx, 130, right, 174], fill=NAVY)
    f_date = font(SANS_B, 26)
    date_txt = "THURSDAY  \u2022  3 DECEMBER 2026"
    tw = d.textlength(date_txt, font=f_date)
    d.text(((W - tw) / 2, 138), date_txt, font=f_date, fill=(255, 255, 255))

    # ---- lead story: Epstein ----
    ly = 192
    pictogram(d, "document", mx, ly + 8, 110)
    f_lead_h = font(SERIF_B, 29)
    lead_head = "EPSTEIN FILES BILL CLEARS SENATE"
    d.text((mx + 132, ly), lead_head, font=f_lead_h, fill=INK)
    f_lead_b = font(SANS, 18)
    lead_body = ("The US Senate passed the Epstein Files Transparency Act, letting "
                 "survivors, state attorneys general and lawmakers sue the Justice "
                 "Department for files it withholds. The bill now sits on "
                 "President Trump's desk.")
    lines = wrap(d, lead_body, f_lead_b, cw - 132)
    draw_lines(d, lines, f_lead_b, mx + 132, ly + 46, 25)
    d.line([mx, 366, right, 366], fill=RULE, width=2)

    # ---- 2x2 grid ----
    grid = [
        ("ASIA", "Kim heads home after historic China visit",
         "North Korea's leader boarded his special train in Tianjin after the "
         "first state visit to China by a North Korean leader since 1982, "
         "following talks with Xi Jinping in Beijing.", "train"),
        ("WASHINGTON", "Trump seeks $1.5 trillion military budget",
         "The president urged Congress to approve a $1.5 trillion defence "
         "budget, saying the US must match China's military build-up.", "shield"),
        ("CARIBBEAN", "Haiti reopens its main public hospital",
         "The General Hospital in Port-au-Prince reopened for the first time "
         "since early 2024, when gangs overran it \u2014 though gangs still "
         "control about 70% of the capital.", "hospital"),
        ("UNITED NATIONS", "UN launches foresight hub to spot global risks",
         "The United Nations launched a new Strategic Foresight Hub to help "
         "the world spot emerging crises early, from conflict to climate "
         "shocks.", "globe"),
    ]
    f_kick = font(SANS_B, 13)
    f_grid_h = font(SERIF_B, 21)
    f_grid_b = font(SANS, 16)
    cell_w = (cw - 24) // 2
    cell_h = 196
    gy0 = 382
    for i, (kicker, head, body, icon) in enumerate(grid):
        cx = mx + (i % 2) * (cell_w + 24)
        cy = gy0 + (i // 2) * (cell_h + 16)
        pictogram(d, icon, cx, cy + 2, 52)
        d.text((cx + 64, cy + 2), kicker, font=f_kick, fill=RED)
        hlines = wrap(d, head, f_grid_h, cell_w - 64)
        draw_lines(d, hlines, f_grid_h, cx + 64, cy + 22, 26)
        blines = wrap(d, body, f_grid_b, cell_w)
        draw_lines(d, blines, f_grid_b, cx, cy + 78, 21)

    d.line([mx, 806, right, 806], fill=RULE, width=2)

    # ---- closing strip: India delimitation ----
    sy = 822
    pictogram(d, "ballot", mx, sy + 6, 64)
    f_strip_h = font(SERIF_B, 24)
    strip_head = "India's upper house takes up delimitation bill"
    d.text((mx + 84, sy), strip_head, font=f_strip_h, fill=INK)
    f_strip_b = font(SANS, 17)
    strip_body = ("The Rajya Sabha began a 16-hour debate on redrawing parliamentary "
                  "seats by population. The lower house passed the bill 363\u2013166 "
                  "on Tuesday.")
    lines = wrap(d, strip_body, f_strip_b, cw - 84)
    draw_lines(d, lines, f_strip_b, mx + 84, sy + 38, 23)

    # ---- footer ----
    d.line([mx, 946, right, 946], fill=RULE, width=2)
    f_foot = font(SANS, 13)
    foot1 = ("Sources: CNN  \u2022  AP  \u2022  Reuters  \u2022  Al Jazeera  \u2022  Yonhap  "
             "\u2022  Lokmat Times  \u2022  Scoop  \u2022  Times Now")
    tw = d.textlength(foot1, font=f_foot)
    d.text(((W - tw) / 2, 956), foot1, font=f_foot, fill=MUTED)
    foot2 = "All six stories happened or were first reported on 3 December 2026  \u2022  make.fun/news-image-20261203"
    tw = d.textlength(foot2, font=f_foot)
    d.text(((W - tw) / 2, 978), foot2, font=f_foot, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
