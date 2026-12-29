# Local review tools

Use the checks relevant to the task. Paths start at the folder containing `SKILL.md`. The four metadata checks require Python 3.9+ and its standard library. Sample boards need Pillow 9.1+. Video contact sheets also need FFmpeg 5.1+. The optional video landmark check uses NumPy 1.20+ and FFmpeg 5.1+ with FFprobe on PATH. Tools read local files. A manual alternative is below. The scripts cannot choose a look or approve project samples for the user.

## Try it

```sh
python scripts/check_all.py references/qc-example.json --observations references/qc-observations.json
python scripts/check_all.py references/qc-example.json --observations references/qc-observations.json --json
```

The example is a synthetic test of the 24 fps flower insert. It contains no media. Expect three shot ranges, one line range, eleven state comparisons, three motion metrics, two export offsets, one line onset, one word onset and two hits. To test a failure, work on a copy and change the lift frame in `hits` from 254 to 255. It should fail even though the offset is less than 300 ms. Replace the example values with independent observations for a real review. Never copy the expected states into the observation fields to manufacture evidence.

## Run individual checks

```sh
python scripts/timeline_check.py review.json
python scripts/continuity_check.py review.json --observations observations.json
python scripts/motion_check.py review.json
python scripts/sync_check.py review.json --json
python scripts/contact_sheet.py preview.mp4 contact.png --around 254 --frames 246 260 263
python scripts/camera_check.py review.json --video export.mp4 --json
python scripts/check_all.py review.json --observations observations.json --video export.mp4
```

For an existing cut containing only `shots` and `cues`, supply missing clock fields with, for example, `python scripts/timeline_check.py cut.json --fps 24 --total-frames 336`. Use the production’s own rate and length. Values supplied both ways must agree. Use `check_all.py` when the same manifest has several tracks. Run the files directly and keep `_qc.py` beside them.

The sheet tool decodes the first video stream in display order. Frame 0 is the first decoded frame of the **input file**. Subtract the global start for a trimmed preview. Use a constant-rate, square-pixel export for a direct comparison with the frame schedule. Specify `--around` for the hit and its neighbors, or `--frames` for individual frames. Use explicit valid frames at the end of a film. Frames are sorted and deduplicated. Choose up to 96 indices per sheet, an unused PNG path and optionally `--columns 3 --width 320`. Inspect the original grid for fine contact. A thumbnail cannot prove one-pixel clearance or correct motion.

## Review manifest

Copy `references/qc-example.json` into the project as a starting point. Use UTF-8 JSON. The global clock requires positive integer `total_frames` and `fps` as an integer or exact string ratio such as `"30000/1001"`. All ranges are zero-based [start,end) on that clock. Use unique IDs within each array. Text IDs are easiest to keep stable. Do not include names, lyric text or source media when IDs suffice. For real use, remove the synthetic marker from both files, replace all fixture values and give the plan and observations the same `revision` ID. If a revision changes, recapture affected observations.

| Array | Required data for a comparison | Interpretation |
|---|---|---|
| `shots` | `id`, `start`, `end` in edit order | Primary coverage from 0 to the exact frame count. Give a deliberate gap its own hold. Overlays stay off this track |
| `cues` | `id`, `start`, `end`, optional `track` | Line spans may cross cuts. Overlap within the same track fails. Assign distinct tracks for intentional simultaneous lines |
| `samples` | `id`, `frame`, optional `view`, `expect` | One row per frame and view in the plan. Read actual states from the separate observations file |
| `tracks` | `id`, `start`, `xy` pairs for consecutive frames, and one or more limits | Use a single landmark and coordinate system. Split tracks at cuts, changes of support or discontinuities |
| `mux` | `id`, signed measured `offset_ms` and agreed `limit_ms` | Compare decoded export audio to the approved mix at several points. The tool compares numbers supplied by the reviewer |
| `hits` | `id`, `frame`, `audio_ms` and `kind` | `contact` uses the nearest frame with half-frame ties going later. `accent` needs a project-specific `limit_ms` |

For sync, add each line’s independent `vocal_ms` and a `highlight` object with `mode` set to `timed`, an onset `frame` inside the line, and its **own** `vocal_ms`. For constant styling use `{"mode":"static"}`. Keep missing timestamps absent or null. Audio times are milliseconds from the film origin after applying any source offset once. The visual minus audio offset can be positive or negative. Line and word each allow an absolute 300 ms. Pass actual visible frames when reporting measured sync. A planned schedule only establishes arithmetic feasibility. Check the highlight’s end and readability visually.

### Continuity samples

Use stable instance IDs. The `actors` and `props` arrays compare counts as well as identity, regardless of order. A duplicate draw such as `["A","B","A","B"]` fails an expectation of `["A","B"]`. Use distinct IDs for intentional reflections. Combine layers of the same actor into one instance per draw before counting. Use `layers` for back-to-front order. Other keys compare exact named states, such as `"owner.flower":"A.right"`, `"weather":"outside-window"` or `"anchor.L1":"upper-left"`. Record the same anchor expectation on both sides of a cut. Record separate `view` values for split panels.

Freeze `expect` before rendering. Record a **separate** `observations.json` from the rendered revision, using `references/qc-observations.json` for the shape. Each observation has the sample ID, frame, view (defaults to `main`), method (`frame` or `draw_log`), a specific evidence reference in `ref` and actual `seen` values. A reference can identify a decoded frame or a trace row. Never create or prefill `seen` from a shot plan. Match the ID, revision, view and frame. Changing the expected values must never alter the recorded observations.

Without the separate file, matching legacy inline values are unverified. Inline disagreements still fail. Missing source details leave a match unverified. The program checks consistency and provenance fields, but cannot authenticate the source or whether a person actually inspected it. Inspect the cited artifact. A trace confirms a draw call only.

Use a draw log, renderer trace or manual frame observations for `seen`. Omit unknown keys. An empty list means zero objects were observed. A correct draw order can still have a faulty alpha mask. Check the pixels, especially fingers, seats, window openings and motion through occluders.

### Motion tracks

Set limits from the chosen staging in logical pixels. `max_step` measures Euclidean distance between neighbors. `max_drift` measures distance from the first sample. `max_hold` counts consecutive identical positions including the first frame. The report names the worst frame per metric. Use world coordinates for a planted foot and prop-local coordinates for a grip. Apply a hold limit only to a moving landmark. A deliberately held cel or an intentional jump may be correct. Watch a flagged passage at delivery speed before changing it.

## Video landmarks

Use a constant-rate square-pixel local export. `references/camera-example.json` models a five-second, 24 fps rightward track on a 320×180 analysis grid. It supplies planned coordinates only. Replace them with the intended geometry of your own cut. Choose a proportional grid that can resolve the movement. Keep the correct frame rate and total length. For a trimmed excerpt, rebase all indices to its first frame.

Add a `camera_grid` [width,height] and a `cameras` array. Each probe has the matching shot ID and 3–12 strictly increasing `frames` in that shot. Supply at least two `anchors` on stable, distinct scenic details, with an ID and projected [x,y] `points` for each frame. Sample eased movement at its actual projected positions. Use the first two points of interest on the same depth plane when testing a push or pull. Their separation must change by more than twice the tolerance. For a lateral track, also check a second depth.

- `patch_radius` defaults to 8 logical pixels. The starting patch is a 17×17 square. Select asymmetric, well-defined landmarks clear of actors, captions, glow and occlusion.
- `search_px` defaults to 28 from the first position. Keep every displacement plus tolerance below that distance. Choose a coarser proportional grid or a shorter excerpt for large travel. `tolerance_px` defaults to 2 on that grid. Choose it before measuring.
- The tool decodes the requested frames and searches for the first patch using normalized correlation, including at its unchanged position. It compares measured displacement with the planned trajectory. A missing move can fail even if the character is moving.
- Weak texture, repeated patterns, large changes of scale, rotations and occlusions can defeat matching. An ambiguous result requires a visual check. A passing sample cannot prove smooth motion across the whole shot. Review the full movement and draw a manual overlay when needed.
- The combined runner includes probes when supplied. A named move in `shots[].camera` without its probe is unverified. Omitted camera metadata does not verify an export. With no video, scheduled probes remain unverified.

## Interpret results

- Exit 0 means all tested comparisons passed, with at least one comparison. Exit 1 means a failed comparison. Exit 2 indicates bad input, missing tools or an execution error. Exit 3 means review or evidence is still needed, or no comparisons ran. A failure takes priority over review flags.
- `--json` on metadata tools includes individual results, including signed offsets where available. Record actual coverage and which fields came from a plan. The scripts cannot verify the provenance of numbers or detect omitted events.
- Missing arrays are unverified for the corresponding checks. Use an explicit empty array only for an intentionally absent track. The primary shot list is required for the timeline check. A missing observation is unverified. A motion limit violation requests review. Unused tracks and approved creative exceptions must be explained in the handoff.
- A clean run never approves the look, the three art checks or V1–V4. Inspect the actual footage, verify the sound by ear and check the full export. The tools do not detect clipping from pixels, recognize vocals or judge a performance.

## Manual path

1. Walk the shot boundaries in order, compare the first and last frames with the delivery clock, then trace each overlapping caption through its cuts.
2. At entry, contact ±1 and exit, count people and props per view. Trace supporting surfaces, finger depth, effect masks, handoff ownership and line placement. Record only what the evidence shows.
3. Overlay adjacent poses. Mark a planted foot, grip or wrist on the logical grid, compare its travel and play the full action. Include a loop seam or the following shot.
4. Use the four rows in `references/timeline-template.md`. Compare measured audio to the visible onset of each event. Record failures, missing evidence and approved exceptions separately.
5. Mark two fixed scenic points at the first, middle and last sampled frames. Measure their travel or separation on the same grid, then confirm against the planned camera path and foreground clearance.
6. Save matched stills and a short playback range for the relevant validation group. Note the reviewer, revision, coverage, defect, fix and retest. Review the final assembly at delivery speed.
