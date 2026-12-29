"""Compare expected and observed draw lists and states at sampled frames."""
from collections import Counter
from _qc import identifier, integer, require, rows, run


def check(data, fps, total, report):
    samples = rows(data, "samples")
    if not samples:
        report.empty("continuity", data, "samples")
    occupied = set()
    for sample in samples:
        frame = integer(sample.get("frame"), "sample.frame")
        view = identifier(sample.get("view", "main"), "view")
        name = f"{sample['id']} f{frame} {view}"
        require((frame, view) not in occupied, f"Combine observations for {name}")
        occupied.add((frame, view))
        if frame >= total:
            report.log("continuity", "fail", name, "Frame outside film")
            continue
        expected = sample.get("expect")
        seen = sample.get("seen", {})
        require(isinstance(expected, dict) and expected, f"Missing expected states for {name}")
        require(isinstance(seen, dict), f"Invalid seen object for {name}")
        for key, target in expected.items():
            value = seen.get(key)
            label = f"{name} {key}"
            if key in ("actors", "props", "layers"):
                require(isinstance(target, list) and all(isinstance(s, str) and s for s in target),
                        f"Use a list of instance IDs for {label}")
                require(len(set(target)) == len(target), f"Give each expected instance a unique ID for {label}")
                if value is not None:
                    require(isinstance(value, list) and all(isinstance(s, str) and s for s in value),
                            f"Invalid observed list for {label}")
            else:
                require(isinstance(target, str) and target, f"Use a named state for {label}")
                require(value is None or isinstance(value, str), f"Invalid observed state for {label}")
            if value is None:
                report.log("continuity", "unverified", label, "Observation missing")
                continue
            match = Counter(target) == Counter(value) if key in ("actors", "props") else target == value
            report.log("continuity", "pass" if match else "fail", label,
                       "Matched" if match else f"Expected {target}, saw {value}")
        for key in seen.keys() - expected.keys():
            report.log("continuity", "unverified", f"{name} {key}", "No expected state")


if __name__ == "__main__":
    raise SystemExit(run(check))
