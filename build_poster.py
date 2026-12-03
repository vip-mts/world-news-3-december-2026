#!/usr/bin/env python3
"""Build the 3 December 2026 world-news poster (1024x1024) with PIL.

Reads assets/hero.webp (AI-generated illustration, no text) and composes a
newspaper front page: masthead, hero strip, lead story, six story cards and
an 'also today' footer. All text is drawn here, so every word is crisp.
Run: python3 build_poster.py  -> writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
CREAM = (246, 241, 227)
NAVY = (27, 42, 74)
NAVY_SOFT = (43, 62, 102)
OCHRE = (198, 138, 46)
RED = (178, 44, 36)
INK = (28, 28, 30)
GREY = (92, 90, 84)
RULE = (180, 172, 150)
WHITE = (250, 248, 242)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    f = font(SANS_B, 17)
    draw.text((x, y), text, font=f, fill=color)
    return draw.textlength(text, font=f)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=OCHRE)
    title = "THE WORLD IN ONE PICTURE"
    tf = font(SERIF_B, 58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 12), title, font=tf, fill=WHITE)
    sub = "T H U R S D A Y   3   D E C E M B E R   2 0 2 6"
    sf = font(SANS_B, 21)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 80), sub, font=sf, fill=OCHRE)

    # ---- hero strip ----
    hero = Image.open(os.path.join(HERE, "assets", "hero.webp")).convert("RGB")
    hw, hh = hero.size
    target_h = 240
    target_w = W
    scale = max(target_w / hw, target_h / hh)
    hero = hero.resize((int(hw * scale) + 1, int(hh * scale) + 1), Image.LANCZOS)
    left = (hero.width - target_w) // 2
    top = (hero.height - target_h) // 2
    hero = hero.crop((left, top, left + target_w, top + target_h))
    img.paste(hero, (0, 120))
    d.rectangle([0, 360, W, 364], fill=OCHRE)

    # ---- lead story ----
    y = 378
    kicker(d, 32, y, "LEAD  •  UKRAINE", RED)
    y += 30
    lead_head = "Russian strikes kill at least 24 across Ukraine"
    hf = font(SERIF_B, 35)
    d.text((32, y), lead_head, font=hf, fill=INK)
    y += 50
    lead_body = ("Missiles and drones hit Kyiv, damaging the German embassy, and six "
                 "people were killed at a bus station in Kharkiv.")
    y = draw_wrapped(d, 32, y, lead_body, font(SANS, 20), W - 64, INK, 26)
    d.line([32, y + 12, W - 32, y + 12], fill=RULE, width=2)

    # ---- story grid: 2 columns x 3 rows ----
    stories = [
        ("NATO  •  BRUSSELS", NAVY_SOFT,
         "Allies split over shooting down Russian missiles",
         "Poland urges NATO to intercept missiles threatening allied land; "
         "the US warns the war could spill over."),
        ("CHINA  •  BEIJING", RED,
         "Xi and Kim vow closer ties in Beijing",
         "Xi pledges \u201csteadfast support\u201d as Kim visits Beijing; "
         "the two agree to deepen cooperation."),
        ("USA  •  WASHINGTON", NAVY_SOFT,
         "Senate votes to open more Epstein files",
         "Senators unanimously pass a bill letting survivors sue for more "
         "files to be released; it now goes to Trump."),
        ("TECHNOLOGY  •  AI CHIPS", (122, 84, 8),
         "Nvidia grilled over AI chips reaching China",
         "Jensen Huang returns to Capitol Hill as lawmakers say Nvidia\u2019s "
         "top lawyer contradicted him on exports."),
        ("INDIA  •  NEW DELHI", (0, 110, 80),
         "India passes women\u2019s reservation bill",
         "The lower house approves 33% of seats for women by a two-thirds "
         "majority; the house grows to 850 seats."),
        ("BUSINESS  •  DETROIT", (122, 84, 8),
         "Ford recalls 704,000 vehicles in the US",
         "The recall covers a potential carbon monoxide leak into the cabin "
         "of more than 700,000 cars and trucks."),
    ]
    gx, gy = 32, y + 26
    col_w = (W - 64 - 28) // 2
    row_h = 122
    for i, (kick, color, head, body) in enumerate(stories):
        cx = gx + (i % 2) * (col_w + 28)
        cy = gy + (i // 2) * row_h
        d.rectangle([cx, cy + 4, cx + 6, cy + 104], fill=color)
        kicker(d, cx + 18, cy, kick, color)
        hy = draw_wrapped(d, cx + 18, cy + 25, head, font(SERIF_B, 21),
                          col_w - 18, INK, 25)
        draw_wrapped(d, cx + 18, hy + 2, body, font(SANS, 16),
                     col_w - 18, GREY, 20)

    # ---- footer: also today ----
    fy = gy + 3 * row_h + 6
    d.line([32, fy, W - 32, fy], fill=RULE, width=2)
    kicker(d, 32, fy + 10, "ALSO TODAY", RED)
    also = ("Houthi missile debris injures 4 in Riyadh  •  UN assembly urges an end to "
            "Israel\u2019s presence in Palestine  •  Storm drives a freighter ashore off "
            "Istanbul  •  Germany plans a \u20ac6.7bn space defence package")
    draw_wrapped(d, 32, fy + 36, also, font(SANS, 16), W - 64, INK, 22)
    src = "Sources: BBC, Reuters, AFP, AP  •  Events of 3 December 2026"
    sf2 = font(SANS, 14)
    sw2 = d.textlength(src, font=sf2)
    d.text(((W - sw2) / 2, H - 26), src, font=sf2, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
