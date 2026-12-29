"""Check primary shot coverage and lyric ranges without rounding the clock."""
from _qc import identifier, integer, rows, run


def check(data, fps, total, report):
    cursor = 0
    for shot in rows(data, "shots", required=True):
        start = integer(shot.get("start"), "shot.start")
        end = integer(shot.get("end"), "shot.end")
        errors = []
        if start != cursor:
            kind = "gap" if start > cursor else "overlap or out-of-order cut"
            errors.append(f"{kind} at frame {start}, expected {cursor}")
        if not start < end <= total:
            errors.append(f"invalid shot range [{start},{end}) for {total} frames")
        report.log("shots", "fail" if errors else "pass", shot["id"],
                   ". ".join(errors) or f"[{start},{end})")
        cursor = end
    if cursor != total:
        report.log("shots", "fail", "tail", f"Last boundary {cursor}, expected {total}")

    cues = rows(data, "cues")
    if not cues:
        report.empty("cue_ranges", data, "cues")
    ends = {}
    for cue in sorted(cues, key=lambda c: integer(c.get("start"), "cue.start")):
        name = cue["id"]
        track = identifier(cue.get("track", "primary"), "cue.track")
        start = cue["start"]
        end = integer(cue.get("end"), "cue.end")
        errors = []
        if not start < end <= total:
            errors.append(f"invalid cue range [{start},{end})")
        if start < ends.get(track, 0):
            errors.append(f"overlap on track {track} at {start}")
        ends[track] = max(end, ends.get(track, 0))
        report.log("cue_ranges", "fail" if errors else "pass", name,
                   ". ".join(errors) or f"[{start},{end})")


if __name__ == "__main__":
    raise SystemExit(run(check))
