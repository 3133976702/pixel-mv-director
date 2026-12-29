# Local review tools

Use only the checks relevant to the task. All paths below start at the folder containing `SKILL.md`. The four metadata tools need Python 3.9+ and its standard library. They read local JSON and write results to the terminal. The separate PNG contact sheet tool also needs Pillow and FFmpeg 5.1+ on PATH. No account, hosted service, extra skill or particular renderer is required. If any tool is unavailable, use the manual method below.

## Try it

```sh
python scripts/check_all.py references/qc-example.json
python scripts/check_all.py references/qc-example.json --json
```

The example is a synthetic test of the 24 fps flower insert. It contains no media. Expect three shot ranges, one line range, eleven state comparisons, three motion metrics, two export offsets, one line onset, one word onset and two hits. To test a failure, work on a copy and change the lift frame in `hits` from 254 to 255. It should fail even though the offset is less than 300 ms. Replace the example values with independent observations for a real review. Never copy the expected states into the observation fields to manufacture evidence.

## Run individual checks

```sh
python scripts/timeline_check.py review.json
python scripts/continuity_check.py review.json
python scripts/motion_check.py review.json
python scripts/sync_check.py review.json --json
python scripts/contact_sheet.py preview.mp4 contact.png --around 254 --frames 246 260 263
```

For an existing cut containing only `shots` and `cues`, supply missing clock fields with, for example, `python scripts/timeline_check.py cut.json --fps 24 --total-frames 336`. Use the production’s own rate and length. Values supplied both ways must agree. Use `check_all.py` when the same manifest has several tracks. Run the files directly and keep `_qc.py` beside them.

The sheet tool decodes the first video stream in display order. Frame 0 is the first decoded frame of the **input file**. Subtract the global start for a trimmed preview. Use a constant-rate, square-pixel export for a direct comparison with the frame schedule. Specify `--around` for the hit and its neighbors, or `--frames` for individual frames. Use explicit valid frames at the end of a film. Frames are sorted and deduplicated. Choose up to 96 indices per sheet, an unused PNG path and optionally `--columns 3 --width 320`. Inspect the original grid for fine contact. A thumbnail cannot prove one-pixel clearance or correct motion.

## Review manifest

Copy `references/qc-example.json` into the project as a starting point. Use UTF-8 JSON. The global clock requires positive integer `total_frames` and `fps` as an integer or exact string ratio such as `"30000/1001"`. All ranges are zero-based [start,end) on that clock. Use unique IDs within each array. Text IDs are easiest to keep stable. Do not include names, lyric text or source media when IDs suffice.

| Array | Required data for a comparison | Interpretation |
|---|---|---|
| `shots` | `id`, `start`, `end` in edit order | Primary coverage from 0 to the exact frame count. Give a deliberate gap its own hold. Overlays stay off this track |
| `cues` | `id`, `start`, `end`, optional `track` | Line spans may cross cuts. Overlap within the same track fails. Assign distinct tracks for intentional simultaneous lines |
| `samples` | `id`, `frame`, optional `view`, `expect` and independently observed `seen` | One row per frame and view. Compare actor and prop lists, depth order, ownership, masks or anchor states at that instant |
| `tracks` | `id`, `start`, `xy` pairs for consecutive frames, and one or more limits | Use a single landmark and coordinate system. Split tracks at cuts, changes of support or discontinuities |
| `mux` | `id`, signed measured `offset_ms` and agreed `limit_ms` | Compare decoded export audio to the approved mix at several points. The tool compares numbers supplied by the reviewer |
| `hits` | `id`, `frame`, `audio_ms` and `kind` | `contact` uses the nearest frame with half-frame ties going later. `accent` needs a project-specific `limit_ms` |

For sync, add each line’s independent `vocal_ms` and a `highlight` object with `mode` set to `timed`, an onset `frame` inside the line, and its **own** `vocal_ms`. For constant styling use `{"mode":"static"}`. Keep missing timestamps absent or null. Audio times are milliseconds from the film origin after applying any source offset once. The visual minus audio offset can be positive or negative. Line and word each allow an absolute 300 ms. Pass actual visible frames when reporting measured sync. A planned schedule only establishes arithmetic feasibility. Check the highlight’s end and readability visually.

### Continuity samples

Use stable instance IDs. The `actors` and `props` arrays compare counts as well as identity, regardless of order. A duplicate draw such as `["A","B","A","B"]` fails an expectation of `["A","B"]`. Use distinct IDs for intentional reflections. Combine layers of the same actor into one instance per draw before counting. Use `layers` for back-to-front order. Other keys compare exact named states, such as `"owner.flower":"A.right"`, `"weather":"outside-window"` or `"anchor.L1":"upper-left"`. Record the same anchor expectation on both sides of a cut. Record separate `view` values for split panels.

Use a draw log, renderer trace or manual frame observations for `seen`. Omit unknown keys. An empty list means zero objects were observed. A correct draw order can still have a faulty alpha mask. Check the pixels, especially fingers, seats, window openings and motion through occluders.

### Motion tracks

Set limits from the chosen staging in logical pixels. `max_step` measures Euclidean distance between neighbors. `max_drift` measures distance from the first sample. `max_hold` counts consecutive identical positions including the first frame. The report names the worst frame per metric. Use world coordinates for a planted foot and prop-local coordinates for a grip. Apply a hold limit only to a moving landmark. A deliberately held cel or an intentional jump may be correct. Watch a flagged passage at delivery speed before changing it.

## Interpret results

- Exit 0 means all tested comparisons passed, with at least one comparison. Exit 1 means a failed comparison. Exit 2 indicates bad input, missing tools or an execution error. Exit 3 means review or evidence is still needed, or no comparisons ran. A failure takes priority over review flags.
- `--json` on metadata tools includes individual results, including signed offsets where available. Record actual coverage and which fields came from a plan. The scripts cannot verify the provenance of numbers or detect omitted events.
- Missing arrays are unverified for the corresponding checks. Use an explicit empty array only for an intentionally absent track. The primary shot list is required for the timeline check. A missing observation is unverified. A motion limit violation requests review. Unused tracks and approved creative exceptions must be explained in the handoff.
- A clean run never approves V1–V4. Inspect the actual footage, verify the sound by ear and check the full export. The tools do not detect clipping from pixels, recognize vocals or judge a performance.

## Manual path

1. Walk the shot boundaries in order, compare the first and last frames with the delivery clock, then trace each overlapping caption through its cuts.
2. At entry, contact ±1 and exit, count people and props per view. Trace supporting surfaces, finger depth, effect masks, handoff ownership and line placement. Record only what the evidence shows.
3. Overlay adjacent poses. Mark a planted foot, grip or wrist on the logical grid, compare its travel and play the full action. Include a loop seam or the following shot.
4. Use the four rows in `references/timeline-template.md`. Compare measured audio to the visible onset of each event. Record failures, missing evidence and approved exceptions separately.
5. Save matched stills and a short playback range for the relevant validation group. Note the reviewer, revision, coverage, defect, fix and retest. Review the final assembly at delivery speed.
