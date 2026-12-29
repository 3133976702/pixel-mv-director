"""Shared input validation and reporting for local metadata checks."""
import argparse
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, label, minimum=None):
    require(type(value) in (int, float) and math.isfinite(value), f"{label} must be finite")
    require(minimum is None or value >= minimum, f"{label} must be >= {minimum}")
    return value


def integer(value, label, minimum=0):
    require(type(value) is int and value >= minimum, f"{label} must be an integer >= {minimum}")
    return value


def identifier(value, label="id"):
    if type(value) in (int, float):
        number(value, label)
    else:
        require(isinstance(value, str) and value.strip(), f"Missing or invalid {label}")
    return str(value)


def read_rate(value):
    require(type(value) in (int, str), "Use an integer fps or an exact ratio such as 30000/1001")
    rate = Fraction(value)
    require(rate > 0, "fps must be positive")
    return rate


def unique_keys(pairs):
    result = {}
    for key, val in pairs:
        require(key not in result, f"Duplicate JSON key {key}")
        result[key] = val
    return result


def rows(data, key, *, required=False):
    items = data.get(key, [])
    require(isinstance(items, list) and (items or not required), f"Invalid or missing {key} array")
    ids = set()
    for i, item in enumerate(items):
        require(isinstance(item, dict), f"Expected an object at {key}[{i}]")
        name = identifier(item.get("id"), f"{key}[{i}].id")
        require(name not in ids, f"Repeated {key} id {name}")
        ids.add(name)
    return items


class Report:
    def __init__(self, observations=None, video=None):
        self.counts = {}
        self.details = []
        self.observations = observations
        self.video = video
        self.camera_decoded = False
        self.synthetic = False

    def log(self, group, status, item, reason, **values):
        self.counts.setdefault(group, Counter())[status] += 1
        self.details.append(dict(check=group, status=status, id=str(item), reason=reason, **values))

    def empty(self, group, data, field):
        # The caller must explicitly declare a track unused with [].
        status = "n/a" if field in data else "unverified"
        self.log(group, status, field, "Declared absent" if field in data else "No data provided")

    def finish(self, as_json):
        statuses = {s for counts in self.counts.values() for s in counts}
        if "fail" in statuses:
            code = 1
        elif statuses & {"unverified", "review"} or "pass" not in statuses:
            code = 3
        else:
            code = 0
        scope = "supplied metadata only"
        if self.camera_decoded:
            scope = "selected video landmarks and supplied metadata"
        if self.synthetic:
            scope = "SYNTHETIC EXAMPLE / " + scope
        if as_json:
            print(json.dumps(dict(scope=scope, counts=self.counts,
                                  details=self.details, exit_code=code), indent=2))
        else:
            print(scope + ". Visual review and listening are still required.")
            for group, counts in self.counts.items():
                print(group, " ".join(f"{key}={n}" for key, n in counts.items()))
            for d in self.details:
                if d["status"] not in {"pass", "n/a"}:
                    print(d["status"], d["check"], d["id"], "-", d["reason"])
        return code


def run(*checks, allow_observations=False, allow_video=False):
    parser = argparse.ArgumentParser(description="Check a local pixel MV review manifest.")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--fps", help="Fill in missing fps, e.g. 24 or 30000/1001")
    parser.add_argument("--total-frames", type=int, help="Fill in missing total_frames")
    parser.add_argument("--json", action="store_true", help="Print all comparisons and offsets")
    if allow_observations:
        parser.add_argument("--observations", type=Path, help="Separate frame or draw-log observations")
    if allow_video:
        parser.add_argument("--video", type=Path, help="Local constant-rate export for camera probes")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        require(isinstance(data, dict), "Expected a JSON object")
        fps = read_rate(data.get("fps", args.fps))
        total = integer(data.get("total_frames", args.total_frames), "total_frames", 1)
        if args.fps is not None:
            require(fps == read_rate(args.fps), "Conflicting fps values")
        if args.total_frames is not None:
            require(total == args.total_frames, "Conflicting total frame counts")
        observed = None
        source = getattr(args, "observations", None)
        if source is not None:
            require(not source.samefile(args.manifest), "Supply a separate observations file")
            observed = json.loads(source.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
            require(isinstance(observed, dict), "Expected an observations object")
        report = Report(observed, getattr(args, "video", None))
        report.synthetic = data.get("synthetic") is True or (observed or {}).get("synthetic") is True
        for check in checks:
            check(data, fps, total, report)
        return report.finish(args.json)
    except (OSError, ValueError, OverflowError, ZeroDivisionError) as exc:
        if args.json:
            print(json.dumps({"error": str(exc), "exit_code": 2}))
        else:
            print("Invalid input:", exc, file=sys.stderr)
        return 2
