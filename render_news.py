#!/usr/bin/env python3
"""Render entry.png: one 1024x1024 image summing up 27 November 2026's world news.

Eight stories, each verified against same-day reporting (Kyiv Post, Dawn,
Al Jazeera, Zark News daily briefing, OneTurn). Deterministic: no clock,
no randomness, no network. Run: python3 render_news.py
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 245, 238)          # warm paper
NAVY = (20, 38, 62)           # masthead
INK = (24, 32, 44)            # headline ink
GREY = (88, 94, 104)          # detail text
GOLD = (212, 175, 105)        # masthead date line
RED = (168, 44, 44)           # rule under masthead
PAPER_LINE = (214, 208, 194)  # row divider

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"

STORIES = [
    ("Russia's 150-drone night over Ukraine",
     "Over 150 drones launched overnight; Zelenskyy warns of a major strike "
     "on the power grid; Estonia scrambles NATO jets.",
     (31, 78, 121)),
    ("EU summit ends with no budget deal",
     "Leaders fail to agree the 2028-2034 budget after 12+ hours; a 45bn euro "
     "Ukraine loan is deferred to December.",
     (168, 50, 50)),
    ("A new chief for the European Central Bank",
     "EU leaders pick Pablo Hernandez de Cos to succeed Christine Lagarde; "
     "he takes over in February.",
     (31, 122, 109)),
    ("New Zealand's election ends in deadlock",
     "Final count: the ruling coalition wins 65 of 130 seats, one short; the "
     "centrist Opportunity Party holds the balance of power.",
     (183, 121, 31)),
    ("Congo Ebola outbreak passes 12,000 cases",
     "12,021 infections and 5,904 deaths; fighting in Ituri forces health "
     "workers to pull back.",
     (91, 74, 138)),
    ("Trump calls GDP figures \u2018fake\u2019",
     "He demands a probe of the Commerce Department after growth was revised "
     "up to 4.3% from 3.4%.",
     (58, 125, 68)),
    ("Thanksgiving storms cut power to 800,000",
     "More than 800,000 US homes lose power in the holiday storms; over "
     "600,000 are still dark.",
     (74, 107, 138)),
    ("Kim orders a bigger nuclear arsenal",
     "North Korea's leader calls for expanding the deployment of tactical "
     "nuclear weapons.",
     (138, 59, 92)),
]


def wrap(draw, text, font, max_width):
    """Greedy word wrap by measured pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    title_f = ImageFont.truetype(SERIF_B, 58)
    date_f = ImageFont.truetype(SANS, 25)
    head_f = ImageFont.truetype(SANS_B, 27)
    det_f = ImageFont.truetype(SANS, 20)
    num_f = ImageFont.truetype(SANS_B, 22)
    foot_f = ImageFont.truetype(SANS, 16)

    # Masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 26), title, font=title_f, fill=(255, 255, 255))
    date = "Friday, 27 November 2026  \u00b7  Eight stories from around the world"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 100), date, font=date_f, fill=GOLD)
    d.rectangle([0, 148, W, 154], fill=RED)

    # Story rows
    top, row_h = 166, 100
    text_x = 96
    max_w = W - text_x - 26
    for i, (headline, detail, color) in enumerate(STORIES):
        y0 = top + i * row_h
        # accent bar + number disc
        d.rectangle([20, y0 + 8, 28, y0 + row_h - 12], fill=color)
        cx, cy, r = 58, y0 + 44, 23
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
        num = str(i + 1)
        nw = d.textlength(num, font=num_f)
        d.text((cx - nw / 2, cy - 15), num, font=num_f, fill=(255, 255, 255))
        # headline (one line) + detail (up to two lines)
        d.text((text_x, y0 + 8), headline, font=head_f, fill=INK)
        lines = wrap(d, detail, det_f, max_w)[:2]
        for j, line in enumerate(lines):
            d.text((text_x, y0 + 44 + j * 25), line, font=det_f, fill=GREY)
        if i < len(STORIES) - 1:
            d.line([20, y0 + row_h - 1, W - 20, y0 + row_h - 1], fill=PAPER_LINE, width=1)

    # Footer
    foot = "Sources: Kyiv Post \u00b7 Dawn \u00b7 Al Jazeera \u00b7 Zark News \u00b7 OneTurn \u2014 all first reported 27 November 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 986), foot, font=foot_f, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
