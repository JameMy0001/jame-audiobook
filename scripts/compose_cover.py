"""Place one or two Thai headline lines on approved 16:9 cover artwork."""

import re
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps, features


SIZE = (1920, 1080)
from storage import FONT as FONT_PATH
LAYOUTS = Path(__file__).resolve().parents[1] / "references/layouts.md"
SHADOW_OFFSET = (2, 4)


def read_layouts():
    layouts = {}
    for row in LAYOUTS.read_text(encoding="utf-8").splitlines():
        if not row.startswith("| "):
            continue
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        if len(cells) != 4 or not cells[2].startswith("("):
            continue
        boxes = [tuple(map(int, re.findall(r"\d+", cell))) for cell in cells[2:]]
        layouts[cells[0]] = (*boxes, "กึ่งกลาง" in cells[2], "กึ่งกลาง" in cells[3])
    return layouts


def looks_like_placeholder(art):
    sample = art.resize((320, 180), Image.Resampling.BOX)
    interior = (8, 8, 312, 172)
    detail = ImageChops.difference(sample, sample.filter(ImageFilter.GaussianBlur(3))).crop(interior)
    if all(sum(channel.histogram()[6:]) < 12 for channel in detail.split()):
        return True

    # The former batch generator darkened every row by 40% from top to bottom.
    # It then printed text on the left. Match the row profile even with the text.
    pixel = sample.load()
    start = pixel[300, 0]
    if max(start) < 14:
        return False
    for y in (30, 60, 90, 120, 150, 179):
        expected = [int(channel * (1 - 0.4 * y / 180)) for channel in start]
        if max(abs(actual - value) for actual, value in zip(pixel[300, y], expected)) > 2:
            return False
    matches = sum(
        max(abs(actual - value) for actual, value in zip(pixel[x, y], pixel[300, y])) <= 2
        for y in range(1, 180, 3) for x in range(1, 320, 3)
    )
    return matches / (60 * 107) >= 0.90


def load_artwork(path):
    try:
        with path.open("rb") as file:
            with Image.open(file) as source:
                source.verify()
            file.seek(0)
            with Image.open(file) as source:
                if getattr(source, "is_animated", False):
                    raise ValueError("Use a single still image as artwork.")
                art = ImageOps.exif_transpose(source)
    except (OSError, SyntaxError, Image.DecompressionBombError) as error:
        raise ValueError(f"Cannot read source artwork {path}: {error}") from error

    width, height = art.size
    if min(width, height) < 540:
        raise ValueError("Use a higher-resolution artwork source (at least 540 px high).")
    if abs(width / height - 16 / 9) > 0.04:
        raise ValueError("Use artwork composed for 16:9 so the crop keeps the intended layout.")
    if ("A" in art.getbands() or "transparency" in art.info) and art.convert("RGBA").getchannel("A").getextrema()[0] < 255:
        raise ValueError("Use opaque full-bleed artwork.")
    cover = ImageOps.fit(art.convert("RGB"), SIZE, Image.Resampling.LANCZOS)
    if looks_like_placeholder(cover):
        raise ValueError("Artwork resembles a solid or gradient placeholder. Supply illustrated scene art.")
    return cover


def text_placement(draw, lines, sizes, area, centered):
    left, top, right, bottom = area
    for reduction in range(0, 17, 2):
        fonts = [
            ImageFont.truetype(str(FONT_PATH), size - reduction, layout_engine=ImageFont.Layout.RAQM)
            for size in sizes
        ]
        bounds = []
        for line, font in zip(lines, fonts):
            x0, y0, _, _ = draw.textbbox((0, 0), line, font=font)
            _, _, x1, y1 = draw.textbbox(SHADOW_OFFSET, line, font=font, stroke_width=1)
            bounds.append((x0, y0, x1, y1))
        widths = [x1 - x0 for x0, _, x1, _ in bounds]
        heights = [y1 - y0 for _, y0, _, y1 in bounds]
        total_height = sum(heights) + 22 * (len(lines) - 1)
        if max(widths) + 12 <= right - left and total_height + 12 <= bottom - top:
            y = top + (bottom - top - total_height) // 2
            placed = []
            for box, width, height, font in zip(bounds, widths, heights, fonts):
                x = left + ((right - left - width) // 2 if centered else 5)
                placed.append((font, (x - box[0], y - box[1])))
                y += height + 22
            return placed
    raise ValueError("Headline does not fit. Shorten the wording or select a wider layout.")



def compose(art, layout, headline, subhead, accent, output):
    if not features.check_feature("raqm") or not FONT_PATH.is_file():
        raise ValueError("Pillow RAQM and Kanit-Bold.ttf are required for Thai text.")
    area, _, centered, _ = read_layouts()[layout]
    lines = [headline, subhead] if subhead else [headline]
    colors = {"ivory": "#F5EDE4", "gold": "#F6DEAC", "lavender": "#D6C2ED", "ice": "#CFE3F5"}
    cover = load_artwork(art)
    draw = ImageDraw.Draw(cover)
    positions = text_placement(draw, lines, (108, 70)[:len(lines)], area, centered)
    dx, dy = SHADOW_OFFSET
    for line, (font, (x, y)), color in zip(lines, positions, (colors[accent], colors["ivory"])):
        draw.text((x + dx, y + dy), line, font=font, fill="#191522", stroke_width=1)
        draw.text((x, y), line, font=font, fill=color)
    cover.save(output, format="PNG", optimize=True)
