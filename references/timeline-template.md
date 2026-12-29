# Frame Timeline Template

Use one schedule for the film, regardless of renderer. Start with the written cut. Import approved timing and the action exposure sheets. Keep the approved soundtrack continuous on the composition clock. Treat unknown measurements as Pending.

## 1. Composition and shot budget

| Field | Decision |
|---|---|
| Cut revision / audio version / start offset | [REVISION] / [SOURCE ID] / [MS FROM SOURCE TO FILM TIME, WITH SIGN] |
| Delivery rate p/q / dimensions / base grid | [FPS AS A RATIO] / [OUTPUT] / [BASE] |
| Duration and last frame | [AUTHORIZED MIX DURATION] / [N OUTPUT FRAMES] / [N − 1] |
| Tracks and order | [WORLD, CHARACTER AND PROP LAYERS, OCCLUDER, LYRICS, UI, AUDIO] |
| Renderer and review scope | [OPTIONAL ROUTE] / [PLANNED, AVAILABLE MEDIA, OR TEST RANGES] |

Use zero-based frame ranges **[S,E)**. S belongs to this shot. E belongs to the next. A 24 fps shot [240,288) shows frames 240 through 287 and has 48 frames.

| Shot | Global [S,E) | E − S | Action ID / local start B | Entry → exit state | Transition / overlay owner | Review frames |
|---|---|---:|---|---|---|---|
| [ID] | [START,END) | [COUNT] | [ID / FRAME OR N/A] | [POSE, PHASE, PROP] | [TYPE AND TRACK] | [GLOBAL FRAMES] |

- Use the actual delivery rate p/q, for example 24/1 or 30000/1001. The frame at a time t in milliseconds is the nearest integer to t × p / (1000 × q), with exact ties going to the later frame. Convert shared cut points **once from absolute time**. Subtract neighboring boundaries for durations. Avoid adding separately rounded durations.
- When audio determines length, use N = ceil(mix duration in seconds × p / q) to retain the tail. Prefer exact sample counts or source timestamps. If delivery fixes N, resolve any disagreement with the approved mix before rendering. Never silently truncate or stretch it.
- The primary shot track starts at 0, ends at N and has neither gaps nor overlaps. Its durations sum to N. Give any intentional gap its own hold. Put masks, effects and cross-cut text on separate tracks. For an overlap-based editor, count each shared interval once and convert the result back to this primary track.
- Plan the exit on the outgoing shot’s card. Render a wipe spanning two shots on one composition-level track. Mark last visible contact, maximum coverage, first clear frame and the owner of the motif, UI and lyric across the transition. Keep a continuing lyric on one global track. A steady pose or hard reveal can be intentional. Use the cut’s approved transition instead of applying a default dissolve to every scene.

## 2. Event and exposure placement

| Event ID | Track / shot / action | Target ms / source | Global G | Local L / action a | End exclusive, if held | Visual minus audio ms | State or trigger / evidence |
|---|---|---|---:|---|---|---|---|
| [ID] | [TRACK / SHOT / ACTION] | [TIME AND STATUS] | [G] | [L / a OR N/A] | [E OR N/A] | [SIGNED OR PENDING] | [OBSERVATION OR PLANNED] |

1. Convert source cue times to film time once. Add the signed start offset to each source timestamp. A source excerpt starting at 2,000 ms at film time zero uses −2,000 ms. Keep only cues in the selected interval. Record line onset, highlighted word, contact, UI and exit as separate events when they differ.
2. For global frame G in a shot starting at S, local frame L = G − S. An action starting at local B uses action frame a = L − B. In reverse, G = S + B + a. Look up the exposure containing a. A repeated cel can have several occurrences, each with its own event list. For a continuing action, carry its original global start and phase across the cut.
3. For source ticks, convert each **cumulative** tick boundary T at frequency H to an absolute output frame using the action start time plus T/H seconds. Subtract consecutive boundaries for holds. At 12 poses/s on 30 fps, the boundaries from zero are 0, 3, 5, 8, 10. The holds are 3, 2, 3, 2. Flag collapsed holds, missing contact frames and one-frame end overruns. Redistribute time around a locked contact or revise the cut. Never silently discard an essential pose.
4. Place a measured contact at the nearest output frame. If this lands on a cut, assign it to the shot that owns that frame and verify visibility. If it lands at N, flag the missing frame and resolve the ending. Compute signed offset as 1000 × G × q / p − cue_ms. Evaluate each lyric line and highlighted word against its own vocal target within 0.3 seconds. That tolerance does not apply to physical contacts.
5. Record active intervals for lyrics, highlights, UI and camera moves. Keep a highlight within its line. Confirm UI only after its cause, count appearances once per event, and respect the approved caps and payoff. Keep one authorized mix on the global track. Match added effects to it only when approved. Preserve silence and tail length.

### Four independent sync checks

For every row, record the export or cut revision, event ID, evidence, signed offset and result. Use **Pass**, **Fail**, **Unverified** (pending evidence), **N/A** (track intentionally absent) or **Approved exception** with a reason and reviewer. Keep creative exceptions visible even if the arithmetic check fails.

| Check | Evidence and comparison | Decision |
|---|---|---|
| Export alignment | Compare the approved mix with the decoded export at identifiable points near the head, middle and tail. Record export time minus reference time | Use the agreed delivery limit. Investigate drift or a clipped tail independently. Matching durations alone prove little |
| Line entrance | Compare the first visible line frame with its vocal onset on the same film clock | Absolute offset ≤ 300 ms. A correct line interval alone leaves sync unverified |
| Timed word | Compare the first frame of the emphasis change with that specific word’s vocal onset. Identify the occurrence if the word repeats | Absolute offset ≤ 300 ms and inside its line. Full-line static coloring has no independently timed change |
| Action or edit accent | Match the visible contact to a confirmed transient. Record a deliberate edit accent separately | A physical contact must land on the nearest frame, with ties going later. For other accents state a project limit or an approved exception |

Listen around each uncertain entrance. An automatic transcription or a nearby peak is a candidate until checked against the performance. If a line has no independent word time, keep its static emphasis legible in the preview and leave the word check unverified. Never copy a line’s onset into a missing word field.

### One line across a cut

Measure safe negative space across **all** intersecting shots. Use the longest overlap as a starting layout, then check faces, the motif, moving masks and UI in the other shots. Key the line’s anchor, alignment, wrap and scale to the cue ID. Keep the highlighted glyphs in the same layout box. A font-weight change should not move the rest of the line. If an anchor is unsafe, first try a safe placement for the whole cue. Otherwise document a motivated move or split and inspect both sides of the cut at speed.

## 3. Worked placement — LIFT

This illustrative schedule uses the flower action in `references/character-frame-template.md`. The 14-second film has 336 frames at 24 fps. The first row groups earlier shots for brevity. All times are planning values.

| Shot | Global [S,E) | Count | Action / B | Entry → exit | Transition / ownership |
|---|---|---:|---|---|---|
| Earlier shots | [0,240) | 240 | — | Establish the ledge | Cut into the hand insert |
| S02 | [240,288) | 48 | LIFT / 6 | Rest → grip → hold | Foreground edge crosses the cut, one lyric layer remains above it |
| S03 | [288,336) | 48 | Hold / 0 | Keep the same stem in the right hand | New framing, clean ending |

| Event | Global | Shot-local | Action | Rule |
|---|---:|---:|---:|---|
| LIFT begins | 246 | 6 | 0 | Hold F0 before the action |
| TOUCH | 252 | 12 | 6 | Fingers touch, ledge still supports the stem |
| LIFT_OFF | 254 | 14 | 8 | Transfer ownership once. Sound verification pending |
| End of LIFT | 264 | 24 | 18, exclusive | Keep F5 until the cut |
| Lyric interval | [274,300) | Starts at S02 local 34 | — | One global line crosses into S03 without a restart |
| Wipe | 285 / 287 / 290 | S02 45 / 47, S03 2 | — | Last visible grip / maximum coverage / first clear grip |

Test G = 253, 254, 255 in order, then seek backward to 253. The flower returns to its source on the earlier frame. A renderer that mutates a counter during playback may fail this check.

For L1 on [274,300), the line keeps its upper-left anchor through frames 287 and 288. A separately timed word may start at 292. The synthetic `references/qc-example.json` uses test values to exercise these comparisons. They are not observations from a recording.

## 4. Reusable frame lookup

Copy this optional plain JavaScript block into a project module. Supply positive integer holds in **delivery frames**, after converting source timing. Expand a ping-pong sequence into explicit occurrences such as 0,1,2,1 before cycling. A one-shot holds its final cel. The caller decides when the action layer ends.

```js
export function checkTimeline(shots, total) {
  if (!Number.isSafeInteger(total) || total < 1) throw Error("Bad length");
  let cursor = 0;
  for (const {start, end} of shots) {
    if (start !== cursor || !Number.isSafeInteger(end) || end <= start)
      throw Error("Gap, overlap or empty shot at " + cursor);
    cursor = end;
  }
  if (cursor !== total) throw Error("Shot track ends at " + cursor);
}

// Source ticks are positive integer durations. Start on an output frame.
// For an unquantized action start, include its exact offset before rounding.
export function holdsFromTicks(ticks, hz, p, q = 1) {
  if (!ticks.length || ![hz, p, q, ...ticks].every(
    n => Number.isSafeInteger(n) && n > 0
  )) throw Error("Bad source timing");
  let sum = 0, prev = 0;
  return ticks.map(t => {
    sum += t;
    const next = Math.round(sum * p / (hz * q));
    const hold = next - prev;
    if (hold < 1) throw Error("Collapsed exposure at tick " + sum);
    prev = next;
    return hold;
  });
}

export function celAt(frame, exposures, cycle = false) {
  if (!Number.isSafeInteger(frame) || !exposures.length)
    throw Error("Missing frame or exposures");
  let length = 0;
  for (const {hold} of exposures) {
    if (!Number.isSafeInteger(hold) || hold <= 0) throw Error("Invalid hold");
    length += hold;
  }
  if (frame < 0) return null;
  let t = cycle ? frame % length : Math.min(frame, length - 1);
  for (const row of exposures) {
    if (t < row.hold) return row.cel;
    t -= row.hold;
  }
  throw Error("Invalid exposure schedule");
}

export const lift = [3, 3, 2, 2, 4, 4].map((hold, i) => ({
  cel: "F" + i, hold
}));

// Transfer occurs at the beginning of the specified zero-based occurrence.
export function pickupTrack(rows, start, transferIndex, source, receiver) {
  if (!Number.isSafeInteger(start) || !Number.isSafeInteger(transferIndex)
      || transferIndex < 0 || transferIndex >= rows.length)
    throw Error("Bad pickup timing");
  const hit = rows.slice(0, transferIndex).reduce((n, r) => n + r.hold, 0);
  return local => {
    const a = local - start;
    return {
      cel: celAt(a, rows) ?? rows[0].cel,
      owner: a < hit ? source : receiver,
      liftOff: a === hit
    };
  };
}

export const liftAt = pickupTrack(lift, 6, 3, "ledge", "hand");
```

For 12 source poses per second at 30 fps, `holdsFromTicks([1,1,1,1,1,1], 12, 30)` gives `[3,2,3,2,3,2]`. Use these holds with the new cut’s cel IDs and start frame. For an event inside a hold, split the row at the event and reuse its cel ID. Schedule a pickup once, even if the subsequent idle repeats.

For carried objects, evaluate ownership from the frame on every seek. The event flag is true once. The new owner persists after that frame. Pass the exit state to the next shot, including when a preview starts directly there.

## 5. Optional Remotion wiring

Use this JSX fragment inside an existing Remotion project with the JavaScript block saved as `timing.js`. Bind the project’s drawing, overlay and soundtrack components in a local React wrapper around `Film`. Pass only serializable project data through Remotion input props. Set the composition to 24 fps and 336 frames for this example. The parent owns global overlays and the continuous soundtrack. Each child receives its own local clock from its Sequence. Position Wipe and Lyric as full-frame overlays in that order. Draw the prop once using the current owner. In the next shot, map the carried pose to its new camera view. For a different edit, supply its own boundaries, exposures, cue ranges and total, then run the track check again.

```jsx
import {Sequence, useCurrentFrame, interpolate} from "remotion";
import {checkTimeline, liftAt} from "./timing.js";

const shots = [
  {id: "earlier", start: 0, end: 240},
  {id: "S02", start: 240, end: 288},
  {id: "S03", start: 288, end: 336}
];
checkTimeline(shots, 336);
const exitGrip = {...liftAt(shots[1].end - shots[1].start - 1), liftOff: false};

function ShotLayer({shot, Draw}) {
  const local = useCurrentFrame();
  const state = shot.id === "S02" ? liftAt(local)
    : shot.id === "S03" ? exitGrip
    : null;
  return <Draw shot={shot.id} local={local} state={state} />;
}

export function Film({Draw, Wipe, Lyric, Soundtrack}) {
  const g = useCurrentFrame();
  const coverage = interpolate(g, [285, 287, 290], [0, 1, 0], {
    extrapolateLeft: "clamp", extrapolateRight: "clamp"
  });
  return <>
    {shots.map(shot => (
      <Sequence key={shot.id} from={shot.start}
        durationInFrames={shot.end - shot.start} name={shot.id}>
        <ShotLayer shot={shot} Draw={Draw} />
      </Sequence>
    ))}
    {coverage > 0 && <Wipe coverage={coverage} globalFrame={g} />}
    {g >= 274 && g < 300 && <Lyric globalFrame={g} />}
    <Soundtrack />
  </>;
}
```

Read the global clock at composition level. Inside a nested Sequence, the local clock already includes parent offsets. Avoid subtracting the shot start twice. Drive transitions from frame values, with strictly increasing interpolation keys and clamped endpoints. Use a step for a one-frame change. Snap moving pixel layers to integer coordinates. Keep CSS timers, wall-clock state and random pose selection out of the render. In another renderer, use the same ranges and frame lookup with its own compositor.

### Camera playback test

Read camera motion from the same absolute frame schedule as the actors. Define its center, start and end projection and easing. Use distinct plane responses for a lateral track when depth should change. Keep matched supports on the same projection. Render sufficient margins. Pick stationary landmarks on `references/scene-template.md`, measure them from the decoded delivery at the same three or more frames and review a full-speed excerpt. Confirm the actor's eye line, text anchor and ground contact through the move. See `references/quality-checks.md` for optional landmark matching.

## 6. Verification and revisions

Check the primary track, every shot’s first and last frame, event ±1 within the film, all loop seams, transition coverage and the final audio tail. Scrub in both directions, then play at delivery speed. Include a matched frame strip and motion with audio for timing claims. Log failed checks by shot, action, global frame and expected state. If a boundary changes, recompute dependent local offsets, held poses, overlays and following cuts from their absolute targets. Recheck affected neighbors and return evidence for changed shots only. Keep uninspected tracks pending.

## 7. Economy and revision planning

Economy preserves user choice and explicit approval of the actual sample set. After approval, use that look as the target for the three art checks. Set the review policy and any spending or time limit before work. For a costly scene, use a short animatic or a reduced-resolution proxy covering preparation, payoff and both sides of the cut. Preserve the delivery clock, motion phases, aspect ratio and audio offset. Test a native-grid crop for contact or thin type. Proxy approval covers only what was visible. Inspect final lighting, edge detail and text again at delivery size.

| Change | Reuse when valid | Rebuild and inspect |
|---|---|---|
| Word timing, wrap or position | Clean picture and unchanged sound | Text on the union of old and new cue spans, including crossed cuts. Check for a one-frame jump or stale word |
| Grip, limb or prop | Unaffected scene layers | All uses of the changed cel or rig, affected masks, reflections, shadows, neighboring contacts and transition handles |
| Shared light, palette or camera | Independent layers only | Every consumer of that setting, including boundaries and effects that sample earlier frames |
| Shot length or mix revision | Frames whose inputs and global timing still agree | Recompute downstream positions and cue offsets. Rebuild affected tracks and validate the complete tail |

Record a cache key per layer using its source revision, global frame range, camera, grid, rate, relevant effect settings, seed and dependencies. Keep an unlettered picture where practical. Reuse a layer only if those inputs still match. If a change affects history-dependent effects, extend the range to a clean restart or rebuild that pass. When layer separation is unavailable, choose the smallest safe rebuild the renderer supports.

| Revision / cause | Old and new ranges | Dependencies and neighbors | Reused / rebuilt | Evidence and remaining budget |
|---|---|---|---|---|
| [ID] | [GLOBAL RANGES] | [LAYERS, OTHER USES, HANDLES] | [DECISION] | [OBSERVED COST OR UNKNOWN, RETEST] |

Moving L1 from [274,300) to [276,302) changes the overlay on [274,302). Include both sides of 288 in the check. If the background and lighting do not use the cue, reuse those layers. Reassemble the master and sweep the export. Verify frame count, audio alignment and tail even when only the lettering changed. Report measured usage when available. Do not promise a percentage saving.
