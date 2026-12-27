---
name: pixel-mv-director
description: >-
  Plan, direct, or review pixel-art music videos (pixel MVs), pixel lyric
  videos, and game UI narrative MVs. Use for storyboards, shot lists,
  directing briefs, director's cuts, draft critiques, acceptance checks,
  audiovisual sync, continuity reviews, and batch revisions of pixel videos.
  Supports planning, review, and tool-assisted production. Excludes standalone
  still images, generic video editing, and renderer installation.
---

# Pixel MV Director

**Direct one story across every shot.** Give UI and sound a narrative purpose. Here, the **director’s cut** is the written, shot-by-shot plan. Approve it and test the highest-risk shots before rendering the full video.

## When to Use / When Not to Use

**Use this workflow when**
- A song needs a pixel-art narrative, lyric collage, or retro-game visual language.
- An existing draft has attractive frames but weak continuity, sync, or emotional escalation.
- A team needs an executable shot plan before choosing a rendering route.

**Choose another workflow when**
- The request is only a still image, generic video edit, or renderer installation.
- The request requires unauthorized use of audio or assets.

## Non-Negotiable Rules

1. **Director before painter.** Lock story beats, shot purposes, continuity, and sound cues before polishing sprites.
2. **Inspect the validation previews before scaling production.** Extract frames, inspect motion, and revise. A successful render still needs visual review.
3. **Study references from actual frames.** Record transferable techniques with timecodes and evidence—timing, layering, palette, occlusion, and shot scale. Separate observation from interpretation. Never copy lyrics, dialogue, names, compositions, character designs, or distinctive assets.
4. **Stage a small number of large, readable actions.** Give each shot one primary action or a deliberate hold. Keep secondary movement subordinate.
5. **Budget and withdraw UI.** Give every interface element a story cause and an approved quota. Remove non-diegetic UI at the emotional payoff.
6. **Require true audiovisual sync.** Keep each line entrance and highlighted word within **0.3 seconds** of its own vocal cue. Log any approved creative offset separately from passes. Never add a bottom caption bar or progress bar as a substitute for designed typography.
7. **Never present unreviewed output as finished.** Label previews, tests, and unresolved defects accurately.

**Choose the execution mode first.** Planning only: deliver a provisional brief or director’s cut and identify missing evidence. Review only: inspect supplied material and report timestamped defects where observable. Production: confirm rights, rendering access, inspection capabilities, and review milestones before execution. Never report a render, measurement, or inspection that did not occur.

## Inputs Checklist

- [ ] Audio file and confirmation that its use is authorized.
- [ ] Lyrics or LRC; identify uncertain words and versioning differences.
- [ ] Word-level timing from an optional speech-to-text/alignment tool, manually corrected against the audio.
- [ ] Reference videos/images, with permission status and intended technique notes.
- [ ] Aspect ratio, duration, resolution, frame rate, target platform specifications, and safe areas.
- [ ] Deliverable format, cover/poster ratios, and review deadline.
- [ ] Desired emotional arc, required motifs, and prohibited content.

Use the checklist for the requested mode. References are optional. If timing is missing, draft a provisional cut and mark unmeasured cues pending. For draft review, request the preview or frames, the approved plan if available, and any audio needed to assess sync.

## Six-Step Workflow

### 1. Assemble the Task Package

Write a one-sentence story promise, the emotional turn, and the intended closing emotion. Package audio, lyrics, timing, references, specifications, rights status, and open questions. Define shot IDs and a change log so reviews refer to evidence rather than vague impressions. When references are supplied, note specific timecodes and the visible or audible evidence for each technique. If playback or frame access is unavailable, report that limit instead of claiming a review.

### 2. Build the Director’s Cut

Use `references/storyboard-template.md` to record **timecode, lyric and sound cues, story purpose, primary action or hold, shot size and framing, layers and occlusion, motif or prop state, lyric placement and highlighted word, UI, exit transition, and continuity lock**.

Apply these narrative checks:

- Introduce the **core motif prop early** and pay it off at the climax.
- Revisit one location to reveal new information. Change the angle for a reveal or keep it locked when the point is to compare states.
- Where absence matters, establish a missing person, object, or action, hold it, and revisit the same framing to make the change unmistakable.
- Every story prop appears at least twice; its second appearance changes meaning or completes an action.
- Lock accessory side, vehicle markings, paired objects, wardrobe, and screen direction.
- Use **one time-anchor system**, two or three recurring landmark anchors, distinguishable color-temperature sections, and fixed character identity colors.

Before rendering, apply Visual Specification, Game-UI Storytelling Discipline, and Sound-First Sync below. Lock the canvas, palette, typography, cue map, continuity rules, and validation plan. Obtain approval of the director’s cut before committing to production.

### 3. Validate Four High-Risk Decisions First

Plan four validation groups in the cut and render them only after approval. Each group may need several matched shots. Name a comparable risk for any missing story element. Define pass and failure conditions, supply stills, and add motion with audio for timing and contact checks. Mark unrendered groups as planned.

| Test | What must be proven |
|---|---|
| V1 — Motif payoff | Compare before and after with matched framing and scale. For a deliberate change, explain why and name what stays fixed. The changed meaning must read without UI. |
| V2 — Absence/presence or matched continuity | Match camera, scale, anchors, and contact across the hold and return. For stories without absence, test an equally risky continuity change. |
| V3 — Contact or transfer | Step through grip, travel, and source removal on the pickup hit frame. Without a pickup, test a handoff, contact, or state change against its cue. |
| V4 — Identity and ending timing | Verify accessory side or another identity marker. The last action and any sound response must fit before the tail ends. |

If a group fails, revise and retest it. Obtain approval for all four groups before the review pass.

### 4. Render and Self-Review

Render a review pass, extract frames around every cue, and make contact sheets. Compare each shot against the shot list; inspect motion at normal speed and critical actions frame by frame. Record defects by shot ID and timecode before calling the pass reviewable.

### 5. Batch Revisions

Collect all small defects, group shared causes, and fix them in one pass. Show before/after evidence for **changed shots only**. Avoid unrelated polish. Run a full re-render only after the revised shots and approach are approved.

### 6. Final QC and Deliver

For a production request, include the reviewed final video, evidence for changed shots, the shot handbook or storyboard, and the approved director’s cut. Add cover/poster artwork and other requested exports only in supported, approved ratios and formats. For a planning/review-only request, label proposed tests and recommendations as unrendered. State known limitations, actual inspection coverage, AI attribution where applicable, and any requested item that is unavailable.

## Visual Specification

- **Resolution:** A useful 16:9 base is **320×180**, enlarged by nearest-neighbor with integer scaling; adapt the base canvas for vertical delivery. Keep coordinates, sprite dimensions, and camera stops on integer pixels.
- **Motion:** Character poses may update at a lower, deliberate rate while camera and output run at the delivery frame rate. Test this separation for sliding feet and uneven pans.
- **Depth:** Build sky/landmarks, far background, characters/ground, then near occluders. Use occluders for reveals and parallax, not to conceal continuity errors.
- **Lighting:** Place the light source first. Avoid uniform brightness; preserve shadow and highlight detail. Wet-ground reflections belong **only inside puddle masks**. Add contact shadows wherever feet, props, or furniture meet surfaces.
- **Characters:** Prioritize readable silhouettes and locked identity colors. Redraw close-ups rather than upscaling distant sprites. Never flip accessory sides. Sequence wind through hair, cloth, and plants with related, delayed phases—not random jitter.
- **Hand contact:** Mark the grip point on the prop and the palm. Show the approach, finger closure, and supported travel. Keep the far fingers behind the prop and the near fingers in front. Check that the grip stays fixed through any turn and that the source is empty once the prop lifts.
- **Transitions:** Prefer occlusion transitions with continuous foot placement, or match shapes between shots. Keep lyric text pinned across an occlusion when it is the viewer’s anchor. Avoid crossfades; reserve hard cuts for information reveals. An aspect-ratio change can itself mark a narrative transition.
- **Lyric typography:** Treat words as collage, not subtitles. Highlight one word per line, place text in negative space, never cover faces, and reserve UI corners. Allow enough reading time without anticipating the vocal by more than the sync tolerance.

## Game-UI Storytelling Discipline

Use **action first, confirmation second**: a prop glows in the hand, travels along a real path, and only then does a counter appear.

Hard caps per video: party/roster **2**, tutorial **2**, inventory **1**, save **1**. Zero is valid for every category. Budget dialogue, messages, and notifications separately in the director’s cut. Count each new message or reappearance once, including a changed reaction icon. A continuous hold counts once. Do not add unapproved categories or exceed approved budgets.

Use at most one modal panel and two persistent corner readouts at once (time/date plus one measured value or observable state). Show a dash for an unknown value. Reveal the action or visible story event first, then confirm only new information. Hide readouts in close-ups, intimate interiors, and at the payoff. Avoid choice boxes, progress bars, and bottom bars. Lyric typography has its own timing and cannot be used to disguise interface text.

If a save screen is used, it must follow a **performed action**: the character reaches the device or completes the gesture, sound responds, and the screen confirms it. Never paste it on as a sticker.

## Sound-First Sync

Inspect the waveform and listen around candidate hits. A nearby peak alone cannot identify the sound. Record confirmed cues in milliseconds. Place contacts on the nearest output frame and log the signed offset (visual time minus audio time). Footsteps land on contact. A pickup leaves its source on the hit frame and stays visible in the hand. Preserve the original mix length and tail; do not stretch audio to rescue a cut.

Preserve intentional silences. Keep ambience audible without masking vocals. Before delivery, listen to the complete mix for harsh beeps, clipped transients, doubled voices, accidental repeats, and an abruptly truncated ending. If audio cannot be played in the available tools, report that limitation and do not claim to have listened.

## Technique-Only Reference Study

Identify the decision behind a reference and test it with original staging.

- Let a transition grow from a moving prop, foreground edge, shadow, doorway, or camera move. Record the last visible contact, the frame of maximum coverage, and the first clear frame. Keep screen direction and grounding continuous. For an iris or split view, lock the focal point or shared baseline across both states.
- Treat game UI as brief story information with a visible cause. Keep modal panels and corner data sparse, in predictable safe areas, and away from faces and the emotional payoff. Count message bubbles and notifications as UI; planned lyric typography remains its own timed layer.
- Alternate establishing, medium, and detail shots according to what the audience needs to understand. Hold the action long enough to read; do not cut merely because the beat is regular.
- Translate a lyric into a change the viewer can see. When a vocal phrase returns, keep a recognizable cue and change the scale, outcome, or setting. Let one highlighted word carry the accent without obscuring the action.
- Change temperature with the light source. In a split view, change one side while keeping a shared landmark or ground line steady. Preserve character identity colors on both sides.
- Use a clear change in pose or silhouette for the main action. Let a small expression or icon carry a quieter reaction. During a hold, move only layers motivated by wind, travel, or camera motion.
- Revisit a motif in a controlled composition after its meaning changes. A matched view should help the audience notice the change.

Record the observed technique, its reference timecode or still ID, and the original version to test in the storyboard. Do not transcribe, reproduce, or package reference frames, dialogue, lyrics, names, exact compositions, or distinctive assets.

## Rendering Routes

| Route | Best fit |
|---|---|
| HTML Canvas | Small 2D scenes, deterministic sprite compositing, quick browser previews. |
| WebGL | Shader lighting, masks, particles, and heavier real-time compositing. |
| Remotion | Code-driven timelines, frame-accurate sequencing, and repeatable exports. |
| Unity | Interactive scene logic, cameras, animation tools, and complex 2D/3D staging. |
| Godot | Lightweight node-based scenes, 2D animation, and controllable exports. |
| Custom code rendering | Full control over deterministic frames, palettes, and unusual pipelines. |
| Pixel-lighting engine such as pixelcore | Specialized pixel lighting and effects; obtained separately and **not included**. |

Respect any required route. Otherwise, choose a compatible route once the validation plan is clear. Planning alone can leave the route open. This skill includes no engine, music, or generation credits.

## Rights and Honesty

The buyer must secure permission to use the music, lyrics, and other assets. Keep timecoded technique notes for reference studies. Identify AI-generated contributions honestly and follow applicable disclosure rules. Describe each contributor’s role and the tools used.

## Acceptance Checklist

- [ ] Lighting preserves silhouette readability, intended focal hierarchy, shadow detail, and continuity between matched shots.
- [ ] Props never cover faces; nothing floats; accessories neither drift nor flip; pickups leave their source on the hit frame without duplication.
- [ ] Each shot has one readable action or deliberate hold. Grips stay fixed, seated figures have weight, and accessories follow the body.
- [ ] Line entrances and highlighted words are within 0.3 seconds of their cues. Report exceptions separately. Text is legible without a bottom bar or progress meter.
- [ ] UI quotas are respected with no unapproved extra UI categories; climax UI is withdrawn.
- [ ] Transitions preserve foot placement; color sections are distinguishable; repeated sections are redesigned rather than reused unchanged.
- [ ] Sound effects are audible, the tail is intact, and a full listen is complete.
- [ ] Reference-study claims cite inspected evidence; production attribution and AI disclosures are complete where required.

## References

- `references/storyboard-template.md` — Load when building the director’s cut, continuity locks, or shot handbook.
- `references/prompt-templates.md` — Use A for production, B for planning or draft review, and C for batch revisions. For a shot table alone, use the storyboard template directly.
- `references/example-case.md` — Load when a concrete example is needed to calibrate motif payoff, UI restraint, or review depth.
