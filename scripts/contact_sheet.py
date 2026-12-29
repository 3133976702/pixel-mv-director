"""Extract exact zero-based display frames from a local clip to a labeled PNG."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("output", type=Path, help="New PNG file, existing parent directory")
    parser.add_argument("--frames", type=int, nargs="+", default=[], help="Exact frame indices")
    parser.add_argument("--around", type=int, nargs="+", default=[], help="Include frame and both neighbors")
    parser.add_argument("--columns", type=int, default=3)
    parser.add_argument("--width", type=int, default=320, help="Thumbnail width in pixels")
    args = parser.parse_args()
    if not args.video.is_file():
        parser.error("Supply a local video file")
    if args.output.suffix.lower() != ".png" or args.output.exists():
        parser.error("Choose an unused PNG path")
    if not 1 <= args.columns <= 10 or not 64 <= args.width <= 640:
        parser.error("Use 1-10 columns and a width of 64-640 pixels")
    if any(i < 0 for i in args.frames + args.around):
        parser.error("Indices must be zero-based and nonnegative")
    frames = sorted(set(args.frames).union(
        i for f in args.around for i in (f - 1, f, f + 1) if i >= 0))
    if not 1 <= len(frames) <= 96:
        parser.error("Select 1-96 unique frames with --frames or --around")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        parser.error("FFmpeg is required on PATH for contact sheets")
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        parser.error("Pillow is required only for contact sheets")

    expression = "+".join(f"eq(n,{i})" for i in frames)
    filters = (f"select='{expression}',scale={args.width}:{2 * args.width}:"
               "force_original_aspect_ratio=decrease:flags=neighbor,setsar=1")
    with TemporaryDirectory() as temp:
        # Decode sequentially so B-frames and non-keyframe cuts preserve display order.
        cmd = [ffmpeg, "-v", "error", "-nostdin", "-xerror", "-protocol_whitelist", "file",
               "-i", str(args.video.resolve()), "-map", "0:v:0", "-an", "-sn", "-dn",
               "-vf", filters, "-frames:v", str(len(frames)), "-fps_mode", "passthrough",
               "-start_number", "0", str(Path(temp) / "%04d.png")]
        subprocess.run(cmd, check=True)
        tiles = sorted(Path(temp).glob("*.png"))
        if len(tiles) != len(frames):
            parser.error(f"Decoded {len(tiles)} of {len(frames)} frames. Check the last index.")
        with Image.open(tiles[0]) as image:
            w, h = image.size
        cols = min(len(frames), args.columns)
        rows = (len(frames) + cols - 1) // cols
        sheet = Image.new("RGB", ((w + 4) * cols + 4, (h + 24) * rows + 4), "#141b28")
        draw = ImageDraw.Draw(sheet)
        for index, (frame, tile) in enumerate(zip(frames, tiles)):
            x, y = 4 + index % cols * (w + 4), 4 + index // cols * (h + 24)
            with Image.open(tile) as image:
                if image.size != (w, h):
                    parser.error("Inconsistent image sizes. Split the source at format changes.")
                sheet.paste(image.convert("RGB"), (x, y))
            draw.text((x + 3, y + h + 4), f"f{frame}", fill="#ffe49e")
        with args.output.open("xb") as stream:
            sheet.save(stream, format="PNG")
    print(f"Wrote {len(frames)} frames to {args.output}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(2)
