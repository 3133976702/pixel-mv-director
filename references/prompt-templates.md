# Prompt Templates

Choose A for production, B for planning or review, or C for batch revisions. Replace placeholders with supplied values, Pending, or N/A. The full-production brief follows the six steps in SKILL.md. Sections 2A–2E belong to Phase 2.

## A) Full-production brief

**When to use:** Use this when the executing agent can create or render shots, inspect screenshots or previews, and revise its own output. It is not intended for a text-only ideation model.

```text
You are the executing agent for a pixel-art lyric video. You may render, inspect your output, and revise it. Do not claim to have inspected a frame or preview that you have not actually inspected.

START WITH TWO USER DECISIONS
For new work or a visual redesign, follow references/art-direction.md before Phase 1. Respond in my language. Show six numbered choices with a visual distinction for each. Offer 1 Arcade Pixel, 2 Oriental HD-2D, 3 Cinematic HD-2D, 4 Hybrid Pixel, 5 Japanese Fighter Pixel and 6 Custom Mix. Show references/style-board.png where supported. Let me combine a character, a setting and a lighting choice, for example 5 + 2 + 3. Keep test grids out of finished scenes. Recommend one and suggest editable settings for aspect, color, acting and lyric/UI treatment. Wait for my selection. Do not treat the suggested default as my reply.

After I choose, make four actual project stills by default. Show A lead, B location without actors, C an integrated action and D a second mood with the proposed typography. Label the set with a revision, present the images or viewable links and ask for approval or changes. Stop for my reply. If I request changes, revise the affected stills and show the set again. Do not proceed on prompts, generic examples, partial approval or your own approval. If no sample can be rendered or displayed, describe the limitation and keep this stage pending.

Only after I approve the displayed revision may you proceed to the full director’s cut and tests. Autonomous and Economy keep these two user decisions. Continue directly when resuming the same approved revision.

PROJECT
[PROJECT_TITLE]

TASK PACKAGE
- Supplied audio and version identifier: [AUDIO_ASSET_AND_VERSION]
- Confirmation that the audio may be used: [RIGHTS_CONFIRMATION]
- Lyrics with line timings, or timing that must first be derived: [LYRICS_AND_TIMINGS]
- Reference frames and notes: [REFERENCE_FRAMES_AND_NOTES]
- Character/prop sheets or instructions for creating them: [CHARACTER_AND_PROP_INPUTS]
- Duration: [DURATION]
- Aspect ratio: [ASPECT_RATIO]
- Delivery resolution and frame rate: [DELIVERY_RESOLUTION_AND_FPS]
- Preferred base resolution, or permission to recommend one: [BASE_RESOLUTION]
- Required rendering route, if any, and constraints: [RENDERING_ROUTE_AND_CONSTRAINTS]
- If character motion is needed, available master, source frames and action constraints: [MASTER_AND_ACTIONS]
- For a timed edit, exact frame rate, audio offset and locked events: [FRAME_CLOCK_AND_CUES]
- Required delivery items: [DELIVERY_REQUIREMENTS]
- Review policy and delegated decisions: [INTERACTIVE BY DEFAULT OR AUTONOMOUS IF DELEGATED]
- Economy option and limits: [ON OR OFF, AVAILABLE BUDGET, TIME OR UNKNOWN]

After the samples are approved, Interactive means I review the written cut, V1–V4 as a set, and changed shots before a full re-render. In Autonomous mode I delegate routine creative review within the agreed scope. Record what you inspected, the decision and who made it. Continue after each successful self-review unless I retained that checkpoint. Never infer rights, new spending or permission to publish or send files. Economy can accompany either policy. Use short previews at delivery speed, preserve the final specifications and run all four tests.

If an input is missing, distinguish a blocking question from a non-blocking assumption. Do not replace the supplied music or fetch unapproved assets.

PHASE 1 — ASSEMBLE AND ANALYZE INPUTS
Inspect the waveform and listen to the recording before locking sync. A nearby peak alone does not identify a sound. Identify musical sections, vocal entrances, isolated transients, and usable visual accents. Record sound hits in milliseconds, not merely as “on the beat.”

Analyze references for transferable techniques: shot scale, negative space, motion economy, palette changes, UI causality, and transition logic. Record inspected timecodes and evidence, separating observation from interpretation. Borrow techniques only. Never copy names, characters, lyrics, logos, distinctive props, exact compositions, or a shot-for-shot sequence. If playback, frames, or audio analysis is unavailable, state the limitation and leave the evidence unverified.

PHASE 2 — BUILD AND APPROVE THE DIRECTOR’S CUT
Complete references/storyboard-template.md before full production. Lock:
- Approved sample revision and its visual decisions. Complete references/scene-template.md with depth planes, landmark motion, supports and masks.
- Core motif, first appearance, payoff, and UI withdrawal at the climax.
- One location revisited for new information, with a new angle for a reveal or matched framing for a comparison.
- An absence/presence setup and its matched camera when the story uses one; otherwise name an equivalent matched continuity/contact test and its pass condition.
- Appearance/payoff chains for every story prop.
- Accessory side, paired objects, pickup/drop logic, and vehicle markings where applicable.
- One in-world time anchor and two or three landmark anchors.
- Color-temperature sections and character identity colors.
- The complete shot table and shot cards: lyric/sound cue, story purpose, shot size, camera/framing, one action or hold, layers/occlusion, motif/prop state, lyric placement and highlighted word, UI, sound hit, exit transition, and continuity lock.

Use one shot per lyric line as the starting structure. Redesign repeated sections rather than copying earlier shots. For each return, identify the recognizable cue, the new information and the reason to cut or hold. Keep deliberate matches. Review adjacent shots for accidental repetition.

2A — Lock UI budgets before approval
Hard quotas per video, with no overrides:
- Party/roster UI: at most 2 uses.
- Tutorial UI: at most 2 uses.
- Inventory UI: at most 1 use.
- Save UI: at most 1 use.

Set separate project budgets for dialogue, messages, and notifications. Count each new message, changed reaction icon, or reappearance once. A continuous hold counts once.

Show the cause before each UI event. A save requires a performed gesture. Use at most one modal panel and two persistent corner readouts at once (time/date plus one measured value or observable state). Hide readouts in close-ups and intimate interiors. Clear all non-diegetic UI by the payoff. Only separately planned lyric text may remain.

2B — Lock character identity
For each character, preserve:
- Silhouette and relative scale: [SILHOUETTE_AND_SCALE_LOCKS]
- Fixed material/identity colors: [IDENTITY_COLORS]
- Accessory anatomical side: [ACCESSORY_SIDE_LOCKS]
- Paired-object details and count: [PAIRED_OBJECT_LOCKS]
- Prop storage, hand, size, damage, and markings: [PROP_LOCKS]

Redraw reverse angles instead of mirroring asymmetrical characters or vehicles. Preserve identity colors under the lighting grade.

2C — Lock lighting, palette, and transitions
Use the approved color-temperature sections. Identify the actual light source behind important highlights and shadows. A pixel-lighting engine is optional; use the chosen rendering route without adding an unapproved dependency.

Plan each exit. For a moving edge or mask, specify its path, last visible contact, maximum coverage, and first clear frame. Track which layers move and which stay pinned. When a phrase returns, keep one recognizable cue and change the image or outcome. Do not use flashes, glitches, or fades to hide unfinished motion.

2D — Set the pixel-art base
Choose a base canvas appropriate to the detail level, then upscale by an integer factor with nearest-neighbor sampling. Common starting points are 320×180 or 384×216 for 16:9, and 180×320 or 216×384 for 9:16. These are options, not mandatory presets.

Keep sprites, typography, and camera movement coherent with the chosen pixel grid. Avoid smoothing and accidental subpixel shimmer. The delivery resolution is not a substitute for an authored base resolution.

2E — Lock sync and validation pass conditions
Place lyric entrances against supplied or measured timings. Keep line entrances and highlighted words within 0.3 seconds of their own vocal cues. Log approved creative offsets separately from passes. Use the storyboard cue log to separate planned and verified timings. For sound hits, record the nearest frame and signed error (visual time minus audio time). Mark exact hit times as pending waveform analysis if the audio is not available. Define each validation group’s expected result and failure condition before rendering.

For animated shots, attach references/character-frame-template.md. Link the approved master or mark it pending. Record the view, scale, root, support, grip layers, cel order, holds, events and loop or exit state. Use one representative action for the relevant validation group. Identify the character’s intention and leading movement. Track support through release or the next cut. Record expected actors, props and mask boundaries per view.

Build one frame schedule with references/timeline-template.md. Number frames from zero, exclude the end of each interval and preserve the audio tail. Record primary shot ranges, global overlay spans, shot-local action starts and event frames. Reconcile each exposure with its intended duration. Use the approved transitions and let a continuing lyric span the cut on one track. Remotion is optional. Lock a safe anchor and wrap per cue across cuts. Track export alignment, line onset, timed word and action accents separately. Static color leaves word timing unverified. If timing data is available, check coverage before rendering. Use the optional review manifest in references/quality-checks.md for expected states and record independent observations after rendering.

Record the cut and apply the selected review policy before rendering the four validation groups.

PHASE 3 — VALIDATE FOUR HIGH-RISK DECISIONS
Once the cut clears the chosen review checkpoint, render these groups.
- V1: motif before and after the change, with matched camera framing and scale. Explain any deliberate differences and name the controls. Withdraw UI at the payoff.
- V2: absence/presence pair from a matched camera when the story uses one; otherwise the approved matched continuity/contact test.
- V3: inspect contact or transfer frame by frame against the measured sound hit. Check the grip, finger overlap, travel, and source removal for a pickup. If the story has no pickup, use the approved equivalent prop-interaction risk.
- V4: identity and ending timing. Check accessory side or another marker. The last action and any sound response must finish before the tail ends.

Provide matched stills and motion previews for contact and transitions. Include audio for timing checks. Check faces, contacts, accessories, paired objects, pickups, markings, pixel grid, UI causality, and continuity. Revise these shots before full production. Include the cast, environment and composite reviews from references/scene-template.md. Test the hardest action in a 5–10 second excerpt with sound or use a shorter source in full. A failed art check blocks further production of the affected look.

For contact, request the hit frame and both neighbors within the film. Compare a registered cel strip with the composited motion at delivery speed. Check the loop seam and the first frame after a cut when applicable. Play the whole approach, contact, supported travel and release or handoff. Record results and apply the review policy to V1–V4 before continuing.

PHASE 4 — RENDER A REVIEW PASS AND SELF-REVIEW
After the cut and all four validation groups clear the chosen review checkpoints, render the review pass. Extract frames around each cue and build contact sheets. Compare each shot with its shot card, inspect the sequence at normal speed, and check critical contacts and transitions frame by frame. Record defects by shot ID and timecode. Do not call a pass reviewable until the evidence is available and inspected.

Watch the story turn once with sound off and explanatory layers hidden if possible. Describe the visible choice and consequence. Restore the layers and sound. Check each panel for repeated actors, leaking effects and text jumps. Use references/quality-checks.md for optional local checks or their manual equivalents. Do not infer visual quality or a listening pass from metadata. Measure actual landmark movement across cuts and within moving shots. Record observations in a separate file with revision, frame, source and method. Never create seen states from expected states.

PHASE 5 — REVISE IN BATCHES
For each review round:
- Group small defects by shot number and defect class.
- Sweep other shots for the same classes.
- Preserve approved story, timing, palette, and composition.
- Return before/after previews at matching timecodes and scale for changed shots only.
- Check every use of a changed cel, recalculate affected local times and review both sides of changed boundaries.
- Include a concise change log and any unresolved defect.
- Apply the chosen approval policy before a full re-render. Invalidate affected ranges, shared assets and transition handles. Reuse clean layers where possible. Review the assembled export in full.

PHASE 6 — FINAL QC AND DELIVERY
Listen through the entire final mix for clipping, doubled voices, harsh effects, and a truncated tail. If playback is unavailable, report audio QC as pending. Sweep the full film for props covering faces, floating contacts, accessory drift or flipping, pickups that do not vanish from their source, earbuds not seated on ears, duplicate props, UI without a cause, lyric sync drift, and unintended palette changes.

Deliver:
- Reviewed master at [DELIVERY_RESOLUTION_AND_FPS], with approval status.
- Editable source or project files, if agreed and supported by the chosen route.
- Asset-origin/rights notes for supplied or generated assets, where applicable.
- Final director’s cut and an honest sound/lyric timing record, with unmeasured events marked.
- Separate findings for export alignment, line timing, word timing and action hits. Distinguish measurements, exceptions and unverified items.
- Four validation-group results and any approval evidence that exists.
- Changed-shot before/after previews and revision log.
- Cover or poster artwork only if requested, in the agreed ratios.
- Reproduction instructions, including base resolution and integer scaling.
- When applicable, the approved character and action sheets, source mapping, shot budget and event placements. Label unproduced assets and pending checks.
- A short list of known limitations, if any.

Identify AI-generated contributions honestly and follow applicable disclosure rules. Do not include copied reference assets or claim rights that were not supplied. Do not claim that unrendered or uninspected shots passed QC.
```

## B) Storyboard / review brief

**When to use:** Use this for a model that will only analyze references, propose ideas, write shot lists, or critique a draft. It does not assume rendering ability.

```text
Act as a director and reviewer for a pixel-art lyric video. You are not being asked to render the film.

For a plan-only task, use Phase 1 to inventory and qualify the inputs and Phase 2 to draft the director’s cut. Define proposed Phase 3 validation groups and leave them marked planned, not passed. For review only, skip story design and shot planning unless the user asks for them. Use the shared rules below and go directly to CRITIQUE THE DRAFT. Inspect only the supplied material. A written plan supports a plan critique, stills support visual checks, and motion or audio claims require the corresponding media. Report missing evidence. Keep unseen visual trials pending. For a critique, compare the actual art to any approved samples. Report the limits of the evidence and whether any declared camera movement appears in the supplied video.

INPUTS
- Song scenario or creative brief: [SCENARIO]
- Audio and confirmation of authorized use, if available: [AUDIO_AND_RIGHTS]
- Lyrics and available line timings: [LYRICS_AND_TIMINGS]
- Reference frames: [REFERENCE_FRAMES]
- Draft video, frames, director’s cut, or notes available for review: [DRAFT]
- Duration, aspect ratio, frame rate, and safe areas: [FORMAT]
- Known character, prop, or location constraints: [CONSTRAINTS]

REFERENCE ANALYSIS
When supplied, cite inspected timecodes or frame IDs and distinguish observation from interpretation. Analyze the references for reusable techniques including composition, shot scale, negative space, color-temperature changes, motion economy, UI causality, and transitions. Do not copy character designs, lyrics, logos, distinctive props, exact compositions, or a complete shot sequence.

PROPOSE THE STORY SYSTEM
1. Propose one core motif prop.
2. Give its first-appearance shot and payoff shot.
3. Explain what physically or emotionally changes at the payoff.
4. Specify when all non-diegetic UI is withdrawn at the climax.
5. Revisit one location for new information. Use a new angle for a reveal or matched framing for a comparison.
6. Design an absence/presence pair with an intentional hold and matched camera when the story calls for it; otherwise propose an equivalent matched continuity/contact risk test.
7. Give every secondary prop an appearance/payoff chain.
8. Lock one in-world time anchor, two or three landmarks, accessory sides, paired objects, vehicle markings where relevant, color-temperature sections, and character identity colors.

WRITE THE SHOT-BY-SHOT PLAN
Use references/storyboard-template.md. Start with one shot per lyric line. For every shot provide:
- Shot number and in/out range.
- Lyric line.
- Story purpose.
- Shot size.
- Camera/framing.
- One primary action or deliberate hold.
- Layers/occlusion, motif/prop state, and continuity lock.
- Exit transition decided in advance.
- UI, if any, and the visible action or event that precedes it.
- Lyric text placement and highlighted word.
- Intended sound-hit type; mark exact milliseconds as pending waveform analysis if audio has not been measured.

Redesign repeated sections. Give returning phrases a familiar cue and a changed visual outcome. For a wipe, note what crosses the frame, what stays pinned, and where contact resumes.

For timed plans, attach references/timeline-template.md with shot ranges, local starts, event IDs and any crossing layers. For character actions, attach references/character-frame-template.md with master, pose sequence, holds, support and handoff states. Plan the same event in both sheets. Use Pending for unavailable evidence. Do not assume an asset generator or renderer is installed.

Apply these rules to both planning and review:
- Hard caps per video: party/roster and tutorial at most 2 each, inventory and save at most 1 each. Set project budgets for dialogue, messages, and notifications. Count each new message, changed reaction icon, or reappearance once. A continuous hold counts once.
- Allow at most one modal panel and two simultaneous persistent corner readouts (time/date plus one value or state). Hide readouts in close-ups and intimate interiors. Withdraw all non-diegetic UI by the payoff.
- V1: compare motif states in matched framing. Explain deliberate changes and what stays fixed.
- V2: compare absence/presence or another matched continuity risk.
- V3: step through pickup and source removal or an equivalent contact, transfer, or state change against its sound cue.
- V4: check accessory side or another identity marker and verify the final action and any sound response fit before the tail ends.
- Give each group a pass condition and a failure condition. Mark unrendered tests planned.

CRITIQUE THE DRAFT, IF ONE IS SUPPLIED
Review it against these acceptance criteria:
- Motif setup and payoff are readable, with UI withdrawn at the climax.
- The second location visit adds new information rather than repeating coverage.
- The absence/presence pair or substitute continuity test has a clear pass condition.
- Prop appearances, payoffs, storage, and pickups are continuous.
- Identity colors, accessory sides, paired objects, and markings do not drift.
- Each shot has one clear action or deliberate hold and a planned exit.
- Repeated sections are redesigned.
- A muted review, where possible, makes the decision and its consequence legible. Explain deliberate matches. Compare view-specific counts, weather masks, grip depth, body support and recovery.
- Each UI event follows a visible cause, fits its approved budget, and leaves faces and the motif readable.
- Lyrics are readable. Line entrances and highlighted words are within 0.3 seconds of their own vocal cues. List approved offsets separately from passes. Check anchor and wrap across cuts. Separate export alignment, line, word and action results. Static emphasis alone leaves word timing unverified.
- Sound hits have been checked by ear and against the waveform. Record confirmed times and visual offsets in milliseconds. Mark missing evidence.
- Lighting sections preserve identity colors.
- Contacts are grounded; nothing floats unintentionally.
- When media permits, compare event neighbors, grip and support, cycle seams, total frame count and the last-to-first frames across cuts. State whether the defect comes from a drawing, its registration, exposure timing or compositing. For a plan-only review, report conflicts in the written schedule separately.
- The four validation groups address the actual production risks where a validation plan was supplied.

Be specific. Use this format:

| Shot / timecode | Severity | Observable defect | Why it fails | Minimal fix | Acceptance test |
|---|---|---|---|---|---|

Example of the required specificity: “Shot [S07], [TIMECODE]: [PROP] crosses [CHARACTER]’s eyes for [DURATION]. Move it [DIRECTION] by [APPROXIMATE AMOUNT] and keep the existing hand contact; approve when both eyes and the prop marking remain visible.”

If no defects are visible, state what you checked and what remains unverified. Do not write vague notes such as “make it more cinematic” or “improve the lighting.” Do not invent defects when no draft was supplied. Separate observed defects from proposed improvements.
```

## C) Batched revision brief

**When to use:** Use this after a draft exists and review has produced several small defects. The aim is one controlled correction pass, not a redesign or immediate full-film render.

```text
Revise the existing pixel-art lyric video in one batched pass.

Use [INTERACTIVE OR EXPLICITLY DELEGATED AUTONOMOUS REVIEW] with [ECONOMY ON OR OFF, BUDGET]. Keep any user-reserved checkpoints. For delegated review, inspect and record changed shots yourself before any authorized full rebuild. Retain the approved visual set for a local fix. A requested redesign needs the style selection and sample review in references/art-direction.md before further production.

APPROVED MATERIAL THAT MUST NOT BE REDESIGNED
- Director’s cut: [APPROVED_DIRECTORS_CUT]
- Character and prop locks: [IDENTITY_AND_CONTINUITY_LOCKS]
- Approved sound and lyric timing: [TIMING_SHEET]
- Current editable source and preview: [CURRENT_SOURCE_AND_PREVIEW]
- Character exposures and frame schedule when available: [ACTION_SHEETS_AND_TIMELINE]
- Output/preview settings: [PREVIEW_SETTINGS]

OBSERVED DEFECTS
- [SHOT / TIMECODE — SMALL DEFECT — REQUESTED CORRECTION]
- [SHOT / TIMECODE — SMALL DEFECT — REQUESTED CORRECTION]
- [SHOT / TIMECODE — SMALL DEFECT — REQUESTED CORRECTION]

Treat this list as seed examples, not a complete scope statement. Sweep the whole film for the same defect classes, including:
- Props covering faces or important motif markings.
- Floating feet, unsupported props, sliding grips, fingers passing through objects, or vehicles above the ground.
- Accessory drift, unintended side changes, or mirrored/flipped asymmetry.
- Picked-up objects that do not vanish from their original location.
- Earbuds or similar accessories not seated on the ears.
- Duplicate props, paired-object mismatches, and changing vehicle markings.
- Duplicate actors per view, weather or particles crossing masks, and brief changes in a continuing lyric’s position or wrap.
- UI appearing without its approved visible trigger.
- A repeated lead leg, sliding support, changing root, duplicated loop endpoint or a held cel that skips a required contact.
- Gaps or overlaps in the primary shot track, a local offset applied twice, or two owners for a cross-cut line or prop.
- Lyric or sound sync displaced by a revision.

RULES
1. Fix the listed defects and all confirmed instances of the same classes in one pass.
2. Preserve approved shot sizes, story information, palette sections, action timing, and transitions unless a defect makes a local change necessary.
3. Keep corrections as small as possible. Do not introduce a new scene, character, UI category, or rendering dependency. Respect all UI caps and approved message budgets.
4. Keep each line entrance and highlighted word within 0.3 seconds of its vocal cue. Record approved exceptions separately and preserve measured sound hits.
5. Do not silently close a defect. If it cannot be fixed, list the shot, cause, and options.
6. Apply the selected review policy before a full rebuild. Reuse unaffected layers and inspect every dependent range. If delivering a revised master, recheck the entire assembly including audio and tail.

For motion fixes use references/character-frame-template.md to identify the affected cel and every occurrence. For timing fixes use references/timeline-template.md to update absolute and local frames, check neighbors and preserve measured audio cues. Include these changes in the existing log. Recheck direct seeks to the frames immediately before, at and after a corrected contact.

RETURN ONLY
1. A compact change log: shot, defect class, correction, and any timing effect.
2. Before/after preview pairs for changed shots only, at identical timecodes, framing, and scale. Add short motion pairs when the defect involves contact or movement.
3. Corresponding editable changed-shot material, if included in the task.
4. A concise sweep-coverage note and unresolved-defect list.

Return comparison images only for changed shots. In Interactive mode wait for my approval before re-rendering the full film. In delegated mode record the evidence for the decision and any remaining limits.
```
