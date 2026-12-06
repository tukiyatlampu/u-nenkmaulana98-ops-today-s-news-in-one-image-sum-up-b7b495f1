#!/usr/bin/env python3
"""Build-time poster generator for news-in-one-image, Sunday 6 Dec 2026.

Draws THE SUNDAY ATLAS (1024x1024) with 8 verified stories. Every fact
below was checked against dated reporting on 6 Dec 2026 (WSJ, CNN, AP,
Reuters, SCMP, Manila Times, Zona Indonesia); each story carries its own
date tag (5 DEC or 6 DEC) on the poster. Deterministic: no network, no
randomness, no clock. Run: python3 draw.py  ->  entry.png (< 1 MiB).
The grader never runs this file; the submitted entrypoint is main.py,
a stdlib copier that copies the committed entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAPER = (247, 243, 234)
INK = (18, 24, 34)
NAVY = (18, 35, 63)
RED = (178, 34, 34)
GREY = (90, 92, 96)
RULE = (198, 192, 180)
WHITE = (255, 255, 255)


def font(name, size):
    paths = [
        os.path.join(HERE, "fonts", name),
        os.path.join("/usr/share/fonts/truetype/dejavu", name),
        os.path.join("/usr/share/fonts/truetype/liberation", name),
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731

# (kicker, headline, deck, date tag)
HERO = (
    "HERO  —  INDONESIA",
    "Riots over Papua self-rule kill 62",
    "11,111 displaced; Hercules airlift evacuates 103 from Wamena",
    "6 DEC",
)

STORIES = [
    ("FORT HOOD",
     "U.S. firing squad executes Fort Hood gunman",
     "Nidal Hasan, killer of 13 in 2009; first military firing squad since WWII",
     "5 DEC"),
    ("PAKISTAN",
     "Militants seize hostages at mining camp",
     "8 dead, 14 injured in attack on Pakistan mine site",
     "6 DEC"),
    ("UKRAINE",
     "MI6: 600,000+ Russian troops killed",
     "1.6M total casualties; 50,000 lost a month, says spy chief",
     "5 DEC"),
    ("MARKETS",
     "Bitcoin crashes to about $43,000",
     "Down ~16% in a day, -27% in a week; Fed decision Wed 9 Dec",
     "6 DEC"),
    ("UNITED STATES",
     "Trump defends foreign policy at Reagan Library",
     "Names UN envoy Mike Waltz press secretary from 1 Jan 2027",
     "6 DEC"),
    ("INDONESIA",
     "Semeru erupts, hot clouds run 5 km",
     "Ash flows reach Besuk Kobokan, Lumajang, East Java",
     "5 DEC"),
    ("THE GULF",
     "F-16 goes down over Strait of Hormuz",
     "Pilot rescued; Saudi coalition downs missile bound for Riyadh",
     "6 DEC"),
]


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


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((48, 22), "THE SUNDAY ATLAS", font=F_SERIF_B(58), fill=WHITE)
    d.text((48, 92), "Sunday 6 December 2026  ·  8 stories  ·  The day in one page",
           font=F_SANS(22), fill=(205, 210, 220))

    # ---- Hero ----
    y = 152
    d.text((48, y), HERO[0], font=F_SANS_B(24), fill=RED)
    d.text((W - 48, y), HERO[3], font=F_SANS_B(22), fill=RED, anchor="ra")
    y += 36
    for line in wrap(d, HERO[1], F_SANS_B(46), W - 96):
        d.text((48, y), line, font=F_SANS_B(46), fill=INK)
        y += 54
    d.text((48, y + 4), HERO[2], font=F_SANS(25), fill=GREY)
    y += 44
    d.line([48, y + 8, W - 48, y + 8], fill=RULE, width=2)

    # ---- Story rows ----
    y += 26
    row_h = 88
    for i, (kick, head, deck, tag) in enumerate(STORIES, start=2):
        d.text((48, y), "%02d" % i, font=F_SERIF_B(30), fill=RED)
        x = 108
        d.text((x, y - 2), kick, font=F_SANS_B(20), fill=RED)
        d.text((W - 48, y - 2), tag, font=F_SANS_B(20), fill=GREY, anchor="ra")
        lines = wrap(d, head, F_SANS_B(26), W - x - 48)
        ly = y + 22
        for line in lines[:1]:
            d.text((x, ly), line, font=F_SANS_B(26), fill=INK)
            ly += 28
        d.text((x, ly), deck, font=F_SANS(20), fill=GREY)
        y += row_h
        if i < len(STORIES) + 1:
            d.line([48, y - 10, W - 48, y - 10], fill=RULE, width=1)

    # ---- Footer ----
    d.line([48, H - 56, W - 48, H - 56], fill=RULE, width=2)
    d.text((48, H - 44),
           "Sources: WSJ · CNN · AP · Reuters · SCMP · Manila Times · Zona Indonesia",
           font=F_SANS(18), fill=GREY)
    d.text((48, H - 20),
           "Figures as reported 5–6 Dec 2026; each story dated on the page.",
           font=F_SANS(18), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s (%d bytes, %s)" % (OUT, size, img.size))
    assert size < 1048576, "entry.png exceeds the 1 MiB cap"


if __name__ == "__main__":
    main()
