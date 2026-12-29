"""Compare projected scenery landmarks with actual decoded frames. Local files only."""
from fractions import Fraction
import json
import math
from pathlib import Path
import shutil
import subprocess

from _qc import integer, number, require, rows, run


def media_command(cmd):
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    require(result.returncode == 0, result.stderr.decode("utf8", "replace")[:400] or "Media decode failed")
    return result.stdout


def decode(video, fps, total, grid, indices):
    require(Path(video).is_file(), "Use a local video file")
    require(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Need FFmpeg and FFprobe on PATH")
    try:
        import numpy as np
    except ImportError:
        raise ValueError("Install NumPy 1.20+ for optional camera measurements or use a manual strip")
    require(hasattr(np.lib.stride_tricks, "sliding_window_view"), "Need NumPy 1.20+")
    w, h = grid
    require(len(indices) * w * h <= 96000000, "Split this check into smaller batches")
    source = ["-protocol_whitelist", "file", "-i", str(video.resolve())]
    probe = json.loads(media_command(["ffprobe", "-v", "error", *source, "-select_streams", "v:0",
        "-show_entries", "stream=width,height,avg_frame_rate,nb_frames,sample_aspect_ratio", "-of", "json"]))
    require(probe.get("streams"), "No video stream")
    meta = probe["streams"][0]
    require(Fraction(meta["avg_frame_rate"]) == fps, "Rate mismatch. Supply the matching CFR export")
    require(meta.get("sample_aspect_ratio", "1:1") in ("1:1", "N/A") and
            meta["width"] * h == meta["height"] * w, "Check grid aspect ratio and square pixels")
    if meta.get("nb_frames", "N/A") != "N/A":
        require(int(meta["nb_frames"]) == total, "Export length differs from manifest")
    indices = sorted(indices)
    expr = "+".join(f"eq(n,{i})" for i in indices)
    vf = f"select='{expr}',scale={w}:{h}:flags=neighbor,format=gray"
    raw = media_command(["ffmpeg", "-v", "error", "-xerror", "-nostdin", *source,
                         "-map", "0:v:0", "-an", "-sn", "-dn", "-vf", vf,
                         "-frames:v", str(len(indices)), "-fps_mode", "passthrough",
                         "-pix_fmt", "gray", "-f", "rawvideo", "pipe:1"])
    require(len(raw) == len(indices) * w * h, "Missing frames. Check the clock and export")
    return dict(zip(indices, np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w)))


def locate(first, current, xy, reach, half):
    """Normalized correlation. Refuse uncertain or repeated patterns."""
    import numpy as np
    x, y = xy
    side = half * 2 + 1
    patch = first[y-half:y+half+1, x-half:x+half+1].astype(np.float32)
    patch -= patch.mean()
    if patch.std() < 7:
        return None, "low contrast"
    patch /= np.linalg.norm(patch)
    x0, y0 = max(0, x-half-reach), max(0, y-half-reach)
    tile = current[y0:y+half+reach+1, x0:x+half+reach+1]
    windows = np.lib.stride_tricks.sliding_window_view(tile, (side, side))
    scores = np.empty(windows.shape[:2], dtype=np.float32)
    for i in range(0, len(windows), 16):
        cells = windows[i:i+16].astype(np.float32)
        cells -= cells.mean(axis=(-2, -1), keepdims=True)
        norms = np.sqrt(np.einsum("ijkl,ijkl->ij", cells, cells))
        scores[i:i+16] = np.einsum("ijkl,kl->ij", cells, patch) / np.maximum(norms, 1e-5)
    j, i = np.unravel_index(scores.argmax(), scores.shape)
    best = float(scores[j, i])
    scores[max(0, j-2):j+3, max(0, i-2):i+3] = -1
    if best < 0.80 or best - float(scores.max()) < 0.055:
        return None, "weak or ambiguous match"
    dx, dy = int(i+x0+half-x), int(j+y0+half-y)
    if max(abs(dx), abs(dy)) >= reach:
        return None, "match on search boundary"
    return (dx, dy), f"correlation {best:.3f}"


def pair(value, label):
    require(isinstance(value, list) and len(value) == 2, f"Expected [x,y] for {label}")
    return [integer(n, label) for n in value]


def check_camera(data, fps, total, report):
    probes = rows(data, "cameras")
    shots = {str(s["id"]): s for s in rows(data, "shots")}
    listed = {str(c["id"]) for c in probes}
    for name, shot in shots.items():
        kind = str(shot.get("camera", "")).lower()
        if name not in listed and any(k in kind for k in ("track", "push", "pan", "tilt", "pull", "crane", "zoom", "dolly")):
            report.log("camera", "unverified", name, "Move declared without a landmark test")
    if not probes:
        if "camera" not in report.counts and (report.video is not None or not report.counts):
            report.log("camera", "unverified", "cameras", "No camera probes supplied")
        return
    grid = pair(data.get("camera_grid"), "camera_grid")
    require(all(32 <= n <= 2048 for n in grid), "Use a 32-2048 px analysis grid")
    indices = set()
    tests = []
    for probe in probes:
        sid = str(probe["id"])
        require(sid in shots, f"No shot for camera {sid}")
        shot = shots[sid]
        begin = integer(shot.get("start"), "start")
        end = integer(shot.get("end"), "end")
        ff = probe.get("frames")
        require(isinstance(ff, list) and 3 <= len(ff) <= 12, f"{sid} needs 3-12 frames")
        ff = [integer(f, "camera frame") for f in ff]
        require(ff == sorted(set(ff)) and begin <= ff[0] < ff[-1] < end <= total,
                f"{sid} frames must increase within one shot")
        indices.update(ff)
        tol = number(probe.get("tolerance_px", 2), "tolerance_px", 0)
        reach = integer(probe.get("search_px", 28), "search_px", 4)
        half = integer(probe.get("patch_radius", 8), "patch_radius", 3)
        require(reach <= 128 and half <= 20, "Use smaller moves or a coarser analysis grid")
        anchors = rows(probe, "anchors", required=True)
        require(len(anchors) >= 2, "Use two or more distinct fixed scenic details")
        origins, destinations = [], []
        for a in anchors:
            points = a.get("points")
            require(isinstance(points, list) and len(points) == len(ff), "Need one point per probe frame")
            points = [pair(p, "landmark") for p in points]
            require(all(half <= x < grid[0]-half and half <= y < grid[1]-half for x, y in points),
                    "Landmark patch extends beyond grid")
            origin = points[0]
            require(all(math.dist(origin, p) >= 2*half+1 for p in origins), "Landmarks must be distinct")
            origins.append(origin)
            destinations.append(points[-1])
            for frame, (x, y) in zip(ff[1:], points[1:]):
                delta = (x-origin[0], y-origin[1])
                require(max(map(abs, delta)) + tol < reach, "Expected shift too large for search_px")
                tests.append((f"{sid}/{a['id']} f{frame}", ff[0], frame, origin, delta, tol, reach, half))
        kind = str(shot.get("camera", "")).lower()
        change = math.dist(*destinations[:2]) - math.dist(*origins[:2])
        if ("push" in kind and change <= 2*tol) or ("pull" in kind and change >= -2*tol):
            report.log("camera", "unverified", sid, "First pair must resolve the intended scale change")
        if any(k in kind for k in ("track", "pan", "tilt", "crane", "zoom", "dolly")):
            if max(math.dist(a,b) for a,b in zip(origins,destinations)) <= tol:
                report.log("camera", "unverified", sid, "Planned move is within tolerance")
    if report.video is None:
        report.log("camera", "unverified", "video", "Supply --video to inspect the export")
        return
    images = decode(report.video, fps, total, grid, indices)
    report.camera_decoded = True
    for name, first, frame, origin, delta, tol, reach, half in tests:
        observed, score = locate(images[first], images[frame], origin, reach, half)
        if observed is None:
            report.log("camera", "review", name, score + ". Inspect the strip or pick another landmark")
            continue
        error = math.dist(observed, delta)
        report.log("camera", "pass" if error <= tol else "fail", name,
                   f"Expected shift {delta}, found {observed}, {score}",
                   expected_px=delta, observed_px=observed, error_px=round(error, 3))


if __name__ == "__main__":
    raise SystemExit(run(check_camera, allow_video=True))
