"""Compare supplied film-clock observations. No audio recognition or muxing."""
from fractions import Fraction
from _qc import integer, number, require, rows, run


def compare(report, group, name, frame, audio, fps, total, limit=300, interval=None):
    if frame is not None:
        integer(frame, f"{group}.frame")
        lo, hi = interval if interval is not None else (0, total)
        if not 0 <= lo <= frame < hi <= total:
            report.log(group, "fail", name, f"Frame {frame} outside valid range [{lo},{hi})")
            return
    if audio is not None:
        cue = Fraction(str(number(audio, "audio time in ms", 0)))
        if cue * fps >= 1000 * total:
            report.log(group, "fail", name, "Audio cue outside film")
            return
    if frame is None or audio is None:
        report.log(group, "unverified", name, "Missing visual frame or independent audio time")
        return
    delta = frame * 1000 / fps - cue
    target = cue * fps / 1000 + Fraction(1, 2)
    nearest = target.numerator // target.denominator
    if limit is None:
        good = frame == nearest
        rule = f"nearest frame {nearest}"
    else:
        good = abs(delta) <= Fraction(str(number(limit, "limit_ms", 0)))
        rule = f"limit {limit} ms"
    report.log(group, "pass" if good else "fail", name,
               f"f{frame}, {float(delta):+.3f} ms, {rule}",
               offset_ms=round(float(delta), 6), nearest_frame=nearest)


def check(data, fps, total, report):
    mux = rows(data, "mux")
    if not mux:
        report.empty("mux", data, "mux")
    for row in mux:
        offset, limit = row.get("offset_ms"), row.get("limit_ms")
        if offset is None or limit is None:
            report.log("mux", "unverified", row["id"], "Missing measured offset or delivery limit")
        else:
            good = abs(number(offset, "offset_ms")) <= number(limit, "limit_ms", 0)
            report.log("mux", "pass" if good else "fail", row["id"],
                       f"{offset:+} ms, limit {limit} ms", offset_ms=offset)

    cues = rows(data, "cues")
    if not cues:
        for group in ("line", "word"):
            report.empty(group, data, "cues")
    for cue in cues:
        name = cue["id"]
        start = integer(cue.get("start"), "cue.start")
        end = integer(cue.get("end"), "cue.end")
        compare(report, "line", name, start, cue.get("vocal_ms"), fps, total, interval=(start, end))
        word = cue.get("highlight")
        if word is None:
            report.log("word", "unverified", name, "Missing independent highlight")
            continue
        require(isinstance(word, dict), f"Expected highlight object for {name}")
        mode = word.get("mode", "timed")
        require(mode in ("static", "timed"), f"Unknown highlight mode for {name}")
        if mode == "static":
            report.log("word", "unverified", name, "Static emphasis has no independent timed onset")
            continue
        compare(report, "word", name, word.get("frame"), word.get("vocal_ms"), fps, total,
                interval=(start, end))

    hits = rows(data, "hits")
    if not hits:
        report.empty("hit", data, "hits")
    for hit in hits:
        kind = hit.get("kind", "contact")
        require(kind in ("contact", "accent"), "Expected contact or accent")
        limit = None
        if kind == "accent":
            limit = hit.get("limit_ms")
            if limit is None:
                report.log("hit", "unverified", hit["id"], "Accent needs its own limit_ms")
                continue
        compare(report, "hit", hit["id"], hit.get("frame"), hit.get("audio_ms"), fps, total, limit)


if __name__ == "__main__":
    raise SystemExit(run(check))
