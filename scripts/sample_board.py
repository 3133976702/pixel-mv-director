"""Assemble four real project stills into one labeled review sheet."""
import argparse
from pathlib import Path
import re
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="Revision ID, e.g. R01")
    parser.add_argument("output", type=Path, help="New .png in an existing folder")
    parser.add_argument("images", type=Path, nargs=4, help="Lead, place, interaction, mood")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,24}", args.revision):
        parser.error("Choose a short revision ID using letters, numbers, dashes, dots or underscores")
    if args.output.suffix.lower() != ".png" or args.output.exists():
        parser.error("Supply a new PNG path")
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageOps
    except ImportError:
        parser.error("Install Pillow for this optional sheet or present separate images")
    tiles = []
    aspect = None
    for source in args.images:
        with Image.open(source) as raw:
            if getattr(raw, "n_frames", 1) > 1:
                parser.error("Select one still frame for each sample")
            tile = ImageOps.exif_transpose(raw).convert("RGBA")
        if aspect is None:
            aspect = tile.width / tile.height
        if abs(tile.width / tile.height - aspect) > 0.001:
            parser.error("Use the same aspect ratio for A-D")
        if any(tile.size == t.size and tile.tobytes() == t.tobytes() for t in tiles):
            parser.error("A-D need distinct images")
        tiles.append(tile)
    w = min(800, max(1, round(800 * aspect)))
    h = min(800, max(1, round(800 / aspect)))
    sheet = Image.new("RGB", (w*2+48, h*2+132), "#0c1522")
    labels = ("A   LEAD", "B   PLACE", "C   INTERACTION", "D   MOOD")
    for n, tile in enumerate(tiles):
        x, y = 16 + n % 2 * (w + 16), 16 + n // 2 * (h + 58)
        image = tile.resize((w, h), Image.Resampling.NEAREST)
        sheet.paste(image, (x, y), image)
        tag = Image.new("RGB", (max(w // 2, 220), 18), "#0c1522")
        ImageDraw.Draw(tag).text((0, 2), f"{labels[n]}   /   {args.revision}", fill="#99f1d7",
                                 font=ImageFont.load_default())
        out_w = min(w, tag.width * 2)
        sheet.paste(tag.resize((out_w, 36), Image.Resampling.NEAREST), (x, y+h+2))
    with args.output.open("xb") as out:
        sheet.save(out, format="PNG")
    print("Review sheet ready. Present it with the source images and wait for the user.")


if __name__ == "__main__":
    try:
        main()
    except OSError as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(2)
