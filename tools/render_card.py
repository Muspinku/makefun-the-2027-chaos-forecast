#!/usr/bin/env python3
"""Render the entry as a shareable card image (assets/entry-card.png).

Reads the exact ENTRY string from main.py, so the card can never drift
from what the program writes to /output/entry.txt. Standard library +
Pillow only. Run from the repo root: python3 tools/render_card.py
"""

import os
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

from main import ENTRY  # noqa: E402

WIDTH, HEIGHT = 1200, 630
BG = (18, 20, 28)
CARD = (30, 33, 48)
ACCENT = (255, 201, 60)
TEXT = (240, 240, 235)
MUTED = (160, 163, 178)


def font(size, bold=False):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([36, 36, WIDTH - 36, HEIGHT - 36],
                           radius=28, fill=CARD)
    draw.rounded_rectangle([36, 36, WIDTH - 36, HEIGHT - 36],
                           radius=28, outline=ACCENT, width=3)
    draw.text((84, 78), "THE 2027 CHAOS FORECAST  ·  make.fun",
              font=font(30, bold=True), fill=ACCENT)
    body = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 44) \
        if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf") \
        else font(44)
    lines = textwrap.wrap(ENTRY, width=38)
    y = 168
    for line in lines:
        draw.text((84, y), line, font=body, fill=TEXT)
        y += 62
    draw.text((84, HEIGHT - 118),
              f"{len(ENTRY)} characters  ·  one line  ·  @muspinku",
              font=font(28), fill=MUTED)
    out = os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), "assets", "entry-card.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "PNG")
    print(f"wrote {out} ({WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
