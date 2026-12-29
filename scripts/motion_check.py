"""Flag unusual motion in contiguous logical-pixel landmark tracks."""
import math
from _qc import integer, number, require, rows, run


def check(data, fps, total, report):
    tracks = rows(data, "tracks")
    if not tracks:
        report.empty("motion", data, "tracks")
    for track in tracks:
        name = track["id"]
        start = integer(track.get("start"), "track.start")
        points = track.get("xy")
        require(isinstance(points, list), f"Expected xy list for {name}")
        if start >= total or start + len(points) > total:
            report.log("motion", "fail", name, "Track outside film")
            continue
        for point in points:
            require(isinstance(point, list) and len(point) == 2, f"Invalid xy for {name}")
            for coord in point:
                number(coord, "landmark coordinate")
        if len(points) < 2:
            report.log("motion", "unverified", name, "Need at least two consecutive samples")
            continue
        limits = [k for k in ("max_step", "max_drift", "max_hold") if k in track]
        if not limits:
            report.log("motion", "unverified", name, "No per-track limit")
            continue
        # Return the worst frame for each threshold to keep long reviews readable.
        hold = 1
        peak = {key: (0, start) for key in limits}
        for i in range(1, len(points)):
            step = math.dist(points[i - 1], points[i])
            hold = hold + 1 if points[i] == points[i - 1] else 1
            values = dict(max_step=step, max_drift=math.dist(points[0], points[i]), max_hold=hold)
            for key in limits:
                if values[key] > peak[key][0]:
                    peak[key] = (values[key], start + i)
        for key in limits:
            limit = (integer(track[key], key, 1) if key == "max_hold"
                     else number(track[key], key, 0))
            value, frame = peak[key]
            status = "review" if value > limit else "pass"
            report.log("motion", status, name, f"{key} {value:.3f} at f{frame}, limit {limit}",
                       metric=key, value=value, frame=frame)


if __name__ == "__main__":
    raise SystemExit(run(check))
