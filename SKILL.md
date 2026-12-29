---
name: pixel-mv-director
description: >-
  Plan, direct, or review pixel-art music videos (pixel MVs), pixel lyric
  videos, and game UI narrative MVs. Use for storyboards, shot lists,
  directing briefs, director's cuts, draft critiques, acceptance checks,
  audiovisual sync, continuity reviews, and batch revisions of pixel videos.
  Includes frame-by-frame character acting, sprite exposure sheets, prop
  contact checks and frame-accurate shot timelines for pixel MVs, including
  optional Remotion sequencing. Use for pixel character and environment art
  direction, pre-production style selection, project sample approval, Japanese
  fighting-game sprites and camera checks. Includes local checks for shot
  coverage, duplicate actors, grip drift and timed highlights.
  Supports planning, review, and tool-assisted production. Excludes standalone
  still images, generic video editing, and renderer installation.
---

# Pixel MV Director

Universal edition · v1.3

**Direct one story across every shot.** Give UI and sound a narrative purpose. Here, the **director’s cut** is the written, shot-by-shot plan. Review it under the chosen approval policy and test the highest-risk shots before rendering the full video.

## Start here — visual choice and user review

On **new MV production or a visual redesign**, read `references/art-direction.md` first. Keep two separate user decisions in the conversation, including in Autonomous and Economy. Only inspect the brief, references and available tools before the first decision.

1. **Ask, then wait.** In the user’s language show all six numbered options in chat and display or link `references/style-board.png` where possible. Offer 1 Arcade Pixel, 2 Oriental HD-2D, 3 Cinematic HD-2D, 4 Hybrid Pixel, 5 Japanese Fighter Pixel and 6 Custom Mix. Explain one visible difference per option. Recommend one with a reason. For compact, hand-drawn fighting-game sprites, point to 5 and keep the scenery separate. Suggest editable defaults for aspect, palette and light, acting and lyric/UI treatment. Accept a number or a combination such as “5 + 2” for characters and scenery. Confirm stated preferences. Stop until the user chooses. A default or silence selects nothing.
2. **Make samples, show them, then wait again.** After selection, produce four original stills for this project by default. A shows the lead or subject, B the empty location, C a composed action and D a contrasting mood or difficult shot with proposed typography. Use the intended aspect and rendering path. Display labeled images or accessible image links together. Ask for approval of this set or specific changes and end the turn. If rendering is unavailable, report what is missing and keep this step open. Prompts and the built-in style illustrations cannot stand in for project images.
3. **Resume only on explicit user approval of the displayed revision.** Revise affected samples first and present the complete updated set again. Save the choice, revision, image IDs, approved features and user decision in the project notes. Reopen affected samples if the look changes materially. Only then begin the full cut, motion validation, batch generation and render. Still approval covers appearance only.

A clear choice submitted from the selector or an earlier menu for this project completes the first decision. Restate it and make only the requested samples. A reference image on its own is a preference. Continue a previously approved look without restarting the menu. For a plan-only task, mark visual decisions provisional. For critique or a local correction that preserves the look, go straight to the requested work. Never expand a review into production.

## When to Use / When Not to Use

**Use this workflow when**
- A song needs a pixel-art narrative, lyric collage, or retro-game visual language.
- An existing draft has attractive frames but weak continuity, sync, or emotional escalation.
- A team needs an executable shot plan before choosing a rendering route.

**Choose another workflow when**
- The request is only a still image, generic video edit, or renderer installation.
- The request requires unauthorized use of audio or assets.

## Non-Negotiable Rules

1. **Director before painter.** Lock story beats, shot purposes, continuity, and sound cues before polishing production sprites. The opening stills are limited look development.
2. **Inspect the validation previews before scaling production.** Extract frames, inspect motion, and revise. A successful render still needs visual review.
3. **Study references from actual frames.** Record transferable techniques with timecodes and evidence—timing, layering, palette, occlusion, and shot scale. Separate observation from interpretation. Never copy lyrics, dialogue, names, compositions, character designs, or distinctive assets.
4. **Stage a small number of large, readable actions.** Give each shot one primary action or a deliberate hold. Keep secondary movement subordinate.
5. **Budget and withdraw UI.** Give every interface element a story cause and an approved quota. Remove non-diegetic UI at the emotional payoff.
6. **Require true audiovisual sync.** Keep each line entrance and timed word highlight within **0.3 seconds** of its own vocal cue. Static emphasis alone leaves word sync unverified. Log any approved creative offset separately from passes. Never add a bottom caption bar or progress bar as a substitute for designed typography.
7. **Never present unreviewed output as finished.** Label previews, tests, and unresolved defects accurately.

**Choose the scope first.** For planning, deliver a provisional brief or director’s cut and identify missing evidence. For review, inspect supplied material and report timestamped defects where observable. For production, confirm rights, rendering access, inspection capabilities and review milestones. Never report a render, measurement or inspection that did not occur.

### Production modes and approval

- **Interactive** is the default for production. Obtain the user's approval of the written cut, the four validation groups together, and any revised shots before a full re-render.
- **Autonomous** applies after the user approves the visual samples and the user delegates creative decisions and routine review, as in “handle it end to end and self-review.” Log a decision, evidence and reviewer at each of those same checkpoints. Proceed on a documented self-review within that delegation. Never label it user approval. A request for high quality alone does not delegate approval.
- **Economy** adds a cost constraint to either policy. With no delegation, keep Interactive approval. Start with the smallest useful motion preview at the real frame rate, test the riskiest actions first, reuse clean layers and re-render only affected ranges. Keep the three art checks and all four narrative tests, final resolution and the full delivery review. Reduce the number of variants and share previews. If a visible problem remains at the spending limit, deliver a labeled work in progress with the unresolved shots.

The policy governs the cut, validation and revision checkpoints after sample approval. The opening choices always belong to the user. Honor explicit user checkpoints. Continue independent work if evidence is missing, label the affected check pending and pause only the dependent step. Delegation grants no new rights, spending, publication or external delivery permissions. If a fix fails again, diagnose the cause before retrying. Respect the agreed budget and report any unresolved limit.

## Inputs Checklist

- [ ] Audio file and confirmation that its use is authorized.
- [ ] Lyrics or LRC; identify uncertain words and versioning differences.
- [ ] Word-level timing from an optional speech-to-text/alignment tool, manually corrected against the audio.
- [ ] Reference videos/images, with permission status and intended technique notes.
- [ ] Aspect ratio, duration, resolution, frame rate, target platform specifications, and safe areas.
- [ ] Deliverable format, cover/poster ratios, and review deadline.
- [ ] For character actions, collect any approved master, supplied cels or clip, intended display size, grip and support constraints.
- [ ] For frame scheduling, record the exact delivery rate, mix start offset, existing shot boundaries and any locked cue frames.
- [ ] Desired emotional arc, required motifs, and prohibited content.
- [ ] Visual targets for the cast, scenery and lighting separately. Note whether each supplied image shows a finished scene, a character on a test background, or one effect.
- [ ] For production, record the approval policy, any Economy constraints, and available time or render budget.

Use the checklist for the requested mode. References are optional. If timing is missing, mark unmeasured cues pending. A provisional cut is appropriate for planning or after visual approval. For draft review, request the preview or frames, the approved plan if available, and any audio needed to assess sync.

## Six-Step Workflow

### 1. Assemble the Task Package

For a new visual production, bring forward the approved sample set and any constraints from the opening exchange. Before that approval, keep work limited to intake and the requested visual tests.

Write a one-sentence story promise, the emotional turn, and the intended closing emotion. Package audio, lyrics, timing, references, specifications, rights status, and open questions. Define shot IDs and a change log so reviews refer to evidence rather than vague impressions. When references are supplied, note specific timecodes and the visible or audible evidence for each technique. If playback or frame access is unavailable, report that limit instead of claiming a review.

### 2. Build the Director’s Cut

Use `references/storyboard-template.md` to record **timecode, lyric and sound cues, story purpose, primary action or hold, shot size and framing, layers and occlusion, motif or prop state, lyric placement and highlighted word, UI, exit transition, and continuity lock**.

Carry the approved choices from `references/art-direction.md` into `references/scene-template.md` for location design, returns and camera targets. Reuse approved images for relevant still comparisons. They do not establish motion or timing.

Apply these narrative checks:

- Introduce the **core motif prop early** and pay it off at the climax.
- Revisit one location to reveal new information. Change the angle for a reveal or keep it locked when the point is to compare states.
- For a returning phrase, name the visual cue the viewer will recognize and the new fact or decision it reveals. Compare adjacent shots for repeated framing, camera motion and action. Keep deliberate matches. Change a redundant shot only when a new viewpoint, reaction or hold clarifies the story.
- Where absence matters, establish a missing person, object, or action, hold it, and revisit the same framing to make the change unmistakable.
- Every story prop appears at least twice; its second appearance changes meaning or completes an action.
- Lock accessory side, vehicle markings, paired objects, wardrobe, and screen direction.
- Use **one time-anchor system**, two or three recurring landmark anchors, distinguishable color-temperature sections, and fixed character identity colors.

For character motion, attach a pose and exposure plan to each relevant shot. For timed edits, map the cut to one global frame schedule. Keep shot, action and cue IDs consistent across both. Use the two chapters below as needed. Planning may stop with a provisional schedule, and a review can use the supplied evidence without rebuilding the plan.

When working with code or a renderer that exposes timing data, reuse the shot list and cue IDs in a local `review.json` following `references/quality-checks.md`. Check shot coverage before rendering. Plan expected states for risky frames. Populate observed states later from draw logs or inspection. Use only the relevant worksheets if no data export is available.

Before rendering, apply Visual Specification, Game-UI Storytelling Discipline, and Sound-First Sync below. Lock the canvas, palette, typography, cue map, continuity rules, and validation plan. Record the cut decision under the selected policy before committing to production.

### 3. Validate Four High-Risk Decisions First

Plan four validation groups in the cut and render them only after the cut clears its checkpoint. Each group may need several matched shots. Name a comparable risk for any missing story element. Define pass and failure conditions, supply stills, and add motion with audio for timing and contact checks. Mark unrendered groups as planned.

**Three art checks before scaling up.** Record each result and the actual preview range on the scene sheet. Map them to the four groups below. No extra user approval rounds are needed.

1. **Cast.** Inspect the lead at the intended size, in relevant views and in motion. Check face, hair, fingers, costume accents, weight and a demanding pose against the master. A construction rig needs a finished silhouette and interior drawing. Reject placeholder limbs, missing facial features or collapsed grips.
2. **Environment.** Hide cast, lyrics, UI and optional glow. Review a day or key-light setup, a contrasting night or alternate setup and the hardest environment when present. Check the focal route, organic variation, depth and light source. Reject obvious stamps, a wall of equally sharp texture or a landmark crossing the hero’s head. Scenes can share a location. Do not introduce an unrelated time of day just to fill the form.
3. **Composite.** Inspect a representative **5–10 second** excerpt at delivery speed with sound, shorter if the source is shorter. Include movement across the ground or a contact, a demanding light change or occlusion, and the planned camera behavior where applicable. Compare stills at entry, midpoint, exit and contact ±1. Confirm that the intended motion actually occurs, including relative movement of depth planes.

Mark an absent element N/A with a reason and test a comparable risk. Unseen output stays planned or unverified. A visible failure blocks scaling that design until repaired. Recheck every affected group after a change. A cost limit, an engine’s early export or a timing pass cannot waive these checks.

| Test | What must be proven |
|---|---|
| V1 — Motif payoff | Compare before and after with matched framing and scale. For a deliberate change, explain why and name what stays fixed. The changed meaning must read without UI. |
| V2 — Absence/presence or matched continuity | Match camera, scale, anchors, and contact across the hold and return. For stories without absence, test an equally risky continuity change. |
| V3 — Contact or transfer | Step through grip, travel, and source removal on the pickup hit frame. Without a pickup, test a handoff, contact, or state change against its cue. |
| V4 — Identity and ending timing | Verify accessory side or another identity marker. The last action and any sound response must fit before the tail ends. |

Use the same four groups for frame review. Compare the motif before and after the change in V1, check matched landmarks and support in V2, step through contact and prop ownership at hit − 1, hit and hit + 1 in V3, and verify identity, exit pose and tail in V4. Include the neighboring shot if the hit sits on a cut.

For V2 and V3, sample expected and observed actor IDs, draw order and prop owners per view. Include both sides of a cut and the full support change. Compare a motion trace if available. Verify the result in the composited frames. Lock expected states before capture. Log observations separately with the actual revision, frame, view, method and evidence reference. Never derive observations from the plan. A provenance label cannot prove someone watched a shot.

If a group fails, revise and retest it. Record all four results with the evidence examined. Once all four pass, apply the chosen approval policy before the review pass.

### 4. Render and Self-Review

Render a review pass, extract frames around every cue, and make contact sheets. Compare each shot against the shot list; inspect motion at normal speed and critical actions frame by frame. Record defects by shot ID and timecode before calling the pass reviewable.

When motion or sync is in scope, inspect the cel strip at 1× and the composited shot at delivery speed. Seek directly to a contact, then approach it from both directions. Confirm the same pose, prop owner, lyric and UI state each time. Compare the last frame of a shot with the first frame of its successor.

Watch the key sequence once muted, with optional lyric and UI layers hidden where possible. Describe what changed and whose decision caused it. If only the caption explains the turn, restage the gesture, reveal or reaction. Restore audio and text to confirm timing. Inspect each split view separately for duplicate people, prop copies and effects leaking through masks.

Use `references/quality-checks.md` for the local commands and manual alternatives. With a full manifest and independently recorded observations, run `python scripts/check_all.py review.json --observations observations.json`. Add `--video export.mp4` to measure planned camera probes. For a draft, run only supported checks. Use `scripts/contact_sheet.py` for exact frame strips. Separate measured results, review flags and missing evidence. The scripts cannot certify acting, clipping, rights or the finished film.

### 5. Batch Revisions

Collect all small defects, group shared causes, and fix them in one pass. Show before/after evidence for **changed shots only**. Avoid unrelated polish. Use the selected review policy for the changed shots and approach before any full re-render.

Classify each motion defect before changing art. A bad pose needs a redraw, a drifting grip needs registration or depth repair, and a late hit needs a timing change. Recheck every occurrence of a revised cel and any neighboring cut affected by a new duration.

Keep clean picture, text and UI separable where practical. Use the revision table in `references/timeline-template.md` to invalidate changed ranges, shared assets and transition handles. Reassemble and review the exported film even when the fix reused cached frames.

### 6. Final QC and Deliver

For a production request, include the reviewed final video, evidence for changed shots, the shot handbook or storyboard, and the approved director’s cut. Add cover/poster artwork and other requested exports only in supported, approved ratios and formats. For a planning/review-only request, label proposed tests and recommendations as unrendered. State known limitations, actual inspection coverage, AI attribution where applicable, and any requested item that is unavailable.

For character or timing work, include the relevant exposure sheets and frame schedule with the storyboard. Distinguish proposed cels, supplied assets and frames actually produced. Retain the approved master and source-to-cel mapping for later corrections. If checks were run, give the tested ranges, unresolved items and evidence source. Distinguish arithmetic on planned timings from observations of an export. State the visual mode and actual art-check results, including open engine warnings and their visible impact. When the chosen tools cannot achieve the locked look, give the best reviewed proof and explain the gap.

## Frame-by-Frame Character Acting

Use `references/character-frame-template.md` for an animated character, a prop interaction or a motion review. It contains a reusable character brief, an exposure sheet, action recipes and a worked pickup. Use the approved art or the project’s chosen tools. The template is self-contained.

1. **Establish one master per character.** Specify the logical grid, rest height, palette, silhouette, accessory sides, facing and a fixed registration point. Plan the entire action’s reach. Keep body scale steady within each view. Derive new views from the approved design.
2. **Block the action.** Identify preparation, contact, weight transfer, recovery and final hold. Give a walk both near and far leads. Track planted feet in world coordinates. Separate a held object from the fingers in front of and behind it. Choose what leads the movement and what settles last. Show a change of intent through the timing of a glance, weight shift or hesitation. For risky grips, inspect the full approach, transfer, carry and eventual release at 1× playback speed.
3. **Time each drawing.** Assign every exposure a source cel, positive hold in output frames and any event. A held drawing can span several frames. Specify one-shot, cycle or ping-pong playback, the exact entry pose and the exit state. Preserve the motion phase through a continuous cut.
4. **Inspect one representative action first.** Compare the first, contact, peak and last frames against the master. Use adjacent-frame overlays to locate slipping, clipping or a changing grip. Verify loops at speed and check transparent edges over both light and dark backgrounds.

## Frame-Accurate Timeline

Use `references/timeline-template.md` when a shot, lyric, action, UI event or transition needs frame placement. It supplies a shot budget, event map, a seekable cel lookup and optional Remotion wiring. The same frame ranges work in other renderers.

1. **Set the film clock.** Choose the exact output rate and total frame count. Use zero-based ranges [start, end), with the end excluded. Convert each absolute boundary once. Adjacent primary shots share a boundary and together cover the full film.
2. **Place actions on that clock.** Global frame = shot start + action start within the shot + frame within the action. A drawing ID does not tell you when it plays. Convert source timing through cumulative boundaries, preserve contact events and flag any pose that gets zero frames.
3. **Coordinate the layers.** Use the composition clock for continuous sound and crossing lyrics. Keep local pose, camera, UI and mask cues tied to their owning shot or track. Keep one owner for each visible prop and text line across overlaps. Snap the final pixel placement after camera movement. Lock one safe text anchor per line across its entire span. Check both sides of every crossed cut, including the first and last few frames. Recompose or plan an explicit move if the anchor stops being safe.
4. **Keep seeking reproducible.** Derive each state from the requested frame. With Remotion, place shots using `Sequence`, read `useCurrentFrame()` in the correct scope and clamp interpolated values. Use the approved cuts, occlusion and deliberate holds. Check boundaries and ending length after each timing revision.

## Visual Specification

- **Resolution:** A useful 16:9 base is **320×180**, enlarged by nearest-neighbor with integer scaling; adapt the base canvas for vertical delivery. Keep coordinates, sprite dimensions, and camera stops on integer pixels.
- **Motion:** Character poses may update at a lower, deliberate rate while camera and output run at the delivery frame rate. Test this separation for sliding feet and uneven pans.
- **Depth:** Build sky/landmarks, far background, characters/ground, then near occluders. Use occluders for reveals and parallax, not to conceal continuity errors.
- **Lighting:** Place the light source first. Avoid uniform brightness; preserve shadow and highlight detail. Wet-ground reflections belong **only inside puddle masks**. Add contact shadows wherever feet, props, or furniture meet surfaces.
- **Characters:** Prioritize readable silhouettes and locked identity colors. Redraw close-ups rather than upscaling distant sprites. Never flip accessory sides. Sequence wind through hair, cloth, and plants with related, delayed phases—not random jitter. For detailed side-view figures, design the face, hands, joints and costume folds at 1×. Use separate close-up art where needed. Match the sprite and ground perspective before lighting.
- **Hand contact:** Mark the grip point on the prop and the palm. Show the approach, finger closure, and supported travel. Keep the far fingers behind the prop and the near fingers in front. Check that the grip stays fixed through any turn and that the source is empty once the prop lifts.
- **Transitions:** Prefer occlusion transitions with continuous foot placement, or match shapes between shots. Keep lyric text pinned across an occlusion when it is the viewer’s anchor. Avoid crossfades; reserve hard cuts for information reveals. An aspect-ratio change can itself mark a narrative transition.
- **Lyric typography:** For work with lyrics on screen, design the words as a collage. Respect a text-free brief. Highlight one word per line, place text in negative space, never cover faces, and reserve UI corners. Allow enough reading time without anticipating the vocal by more than the sync tolerance.

## Game-UI Storytelling Discipline

Use **action first, confirmation second**: a prop glows in the hand, travels along a real path, and only then does a counter appear.

Hard caps per video: party/roster **2**, tutorial **2**, inventory **1**, save **1**. Zero is valid for every category. Budget dialogue, messages, and notifications separately in the director’s cut. Count each new message or reappearance once, including a changed reaction icon. A continuous hold counts once. Do not add unapproved categories or exceed approved budgets.

Use at most one modal panel and two persistent corner readouts at once (time/date plus one measured value or observable state). Show a dash for an unknown value. Reveal the action or visible story event first, then confirm only new information. Hide readouts in close-ups, intimate interiors, and at the payoff. Avoid choice boxes, progress bars, and bottom bars. Lyric typography has its own timing and cannot be used to disguise interface text.

If a save screen is used, it must follow a **performed action**: the character reaches the device or completes the gesture, sound responds, and the screen confirms it. Never paste it on as a sticker.

## Sound-First Sync

Report **export alignment, line onset, word emphasis and action accents** independently using the four rows in `references/timeline-template.md`. A clean mux says nothing about a particular word. Use the actual word onset and a separately triggered highlight. If the word is colored for the entire line, record static styling and leave word timing unverified. An intentional exception needs its own reason and approval.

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

Respect any required route. For a new production, identify a compatible route for the samples, then confirm it against the validation plan. If samples use a different tool, disclose the difference and match them in the chosen renderer before scaling up. Planning alone can leave the route open. This skill includes no engine, music, or generation credits.

## Rights and Honesty

The buyer must secure permission to use the music, lyrics, and other assets. Keep timecoded technique notes for reference studies. Identify AI-generated contributions honestly and follow applicable disclosure rules. Describe each contributor’s role and the tools used.

## Acceptance Checklist

- [ ] For a new look, the user selected the direction and explicitly approved the displayed project samples. Their revision matches this production.
- [ ] Cast, environment and composite tests have evidence at the final display scale. Artistic failures stay open regardless of technical scores.
- [ ] Expected states and observed states come from separate steps. Confirm camera movement against landmarks in decoded frames. Explain deliberate locks or blocked checks.
- [ ] Lighting preserves silhouette readability, intended focal hierarchy, shadow detail, and continuity between matched shots.
- [ ] Props never cover faces; nothing floats; accessories neither drift nor flip; pickups leave their source on the hit frame without duplication.
- [ ] Each shot has one readable action or deliberate hold. Grips stay fixed, seated figures have weight, and accessories follow the body.
- [ ] Export alignment, line timing, word timing and action hits have separate evidence. Check each measured line and timed word against its own cue within 0.3 seconds. List static styling, missing evidence and approved deviations separately. Check anchor stability and legibility without a bottom bar or progress meter.
- [ ] UI quotas are respected with no unapproved extra UI categories; climax UI is withdrawn.
- [ ] Transitions preserve foot placement; color sections are distinguishable; repeated sections are redesigned rather than reused unchanged.
- [ ] The story turn reads in a muted review. Recheck each affected cut at delivery speed with sound restored and verify final resolution, timing and tail after assembly.
- [ ] Sound effects are audible, the tail is intact, and a full listen is complete.
- [ ] Where applicable, cels share a registered scale and palette, support points hold, grip depth is correct, and cycles join without a duplicated end pose.
- [ ] Where applicable, every primary frame belongs to one shot, event times resolve to visible exposures, global and local positions agree, and cross-cut overlays have one owner.
- [ ] Reference-study claims cite inspected evidence; production attribution and AI disclosures are complete where required.

## References

- `references/art-direction.md` — First exchange, style choices, four project stills and revision handling. Show the six studies in `references/style-board.png` where available. The optional offline `references/style-picker.html` illustrates choices and prepares a reply. Show the options directly in chat even when the viewer is available.
- `references/scene-template.md` — Use for environment construction, three art reviews, multi-plane movement and camera evidence.
- `references/storyboard-template.md` — Load when building the director’s cut, continuity locks, or shot handbook.
- `references/prompt-templates.md` — Use A for production, B for planning or draft review, and C for batch revisions. For a shot table alone, use the storyboard template directly.
- `references/character-frame-template.md` — Load for character masters, per-cel holds, gait, grips, transfers and frame review.
- `references/timeline-template.md` — Load for frame budgets, cue placement, exposure playback, transitions and optional Remotion integration.
- `references/example-case.md` — Load when a concrete example is needed to calibrate motif payoff, UI restraint, or review depth.
- `references/quality-checks.md` — Local and manual checks, limits, paired examples in `references/qc-example.json` and `references/qc-observations.json`, and an optional `references/camera-example.json` for the video probe.
