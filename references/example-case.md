# Fictional Worked Example: “A Ticket Past the Night”

This is an invented 32-second excerpt from a fictional song. There is no accompanying recording, artist, or real production. All lyrics, timings, interfaces, and visual details below exist only to demonstrate the workflow.

## Visual handoff example

For a new production the buyer first chooses among the six options in `references/art-direction.md`. Suppose they choose Hybrid Pixel with a quiet palette. A would show the conductor and patched thumb, B the empty carriage with a legible seat number, C a supported grip on the punch and D the dawn return with sample type. If the window glow washes out the ticket in D, keep A–C and revise D. Present the set again and wait for approval. The following written example assumes that choice for planning. No images, user decisions or motion checks for this story have actually been produced.

## Premise

A night-train conductor repeatedly works an empty carriage. A paper ticket, a closed route map, and an unused passenger seat suggest that the conductor is waiting for someone else to authorize the journey. The conductor reveals a hand-drawn route extension, punches the ticket, and takes the empty seat at dawn.

The example uses 24 fps and a 320×180 base canvas, scaled 6× to 1920×1080 with nearest-neighbor sampling. All cue times are hypothetical. No audio or frames were inspected.

## Core motif and payoff

- **Core motif:** An ivory paper ticket with a coral corner and two empty punch guides.
- **First appearance:** Shot 1, visible in the conductor’s left ticket pouch.
- **Physical payoff:** Shot 7, the conductor punches two holes through the guides.
- **Narrative payoff:** Shot 8, the punched ticket rests visibly on the conductor’s lap as they occupy the formerly empty passenger seat. The ticket no longer represents deferred permission; it records a chosen journey.
- **Recognition beat — Shot 4:** As the pouch opens, reveal “3B” printed beneath the ticket’s coral corner. Its stencil matches the seat plate established in Shot 3. Hold long enough to read it. Do not explain who owns the ticket yet.
- **UI withdrawal:** All game-like UI is cleared before Shot 7 (by 24,000 ms), so the punch and the occupied seat need no numerical confirmation. The lyric may remain briefly in Shot 8, then clears to leave a clean seat-and-ticket hold.

## Same location twice

**Location:** The forward end of Carriage 03, including the route console.

- **Shot A — Shot 1:** A wide view from the carriage rear shows the official route map as a closed loop. Information 1: the conductor’s duties never extend beyond the depot.
- **Shot B — Shot 5:** A reverse angle from inside the console recess shows the back of a fold-out map panel. When the conductor turns the route selector, a hand-inked extension labeled **DAWN** becomes visible. Information 2: an alternative route was always present but hidden from the original angle.

The second shot uses new geometry and information, not a recycled background.

## Absence shot

- **Shot 3:** Hold the locked view of empty seat 3B for four seconds. For the first 1.5 seconds, nothing moves. Passing light then crosses the cushion and reveals the seat plate. Nobody enters. Leave the final half-second still.
- **Shot 8:** The same camera position, height, angle, and framing show the conductor seated in 3B. Dawn lighting changes, but the seat, window, and camera do not drift.

## Prop chain and continuity

| Prop | Appears | Payoff | Continuity rule |
|---|---:|---:|---|
| Paper ticket | Shot 1 | Shot 8 | Ivory with coral corner; stored in the left pouch until needed; two holes after Shot 7 |
| Hand punch | Shot 2 | Shot 7 | Dark metal with one amber grip mark. Unclip in Shot 2, keep it tethered at the right hip through Shot 6, then use it in the right hand |
| Fold-out route map | Shot 1 | Shot 5 | Printed loop on the front; hand-inked DAWN extension only on the reverse |

Additional locks:

- The conductor’s brass watch stays on the **left wrist**.
- Both charcoal gloves remain present; the left glove alone has a patched thumb.
- The pouch flap reveals the ticket in Shot 4. The silhouette wipe after Shot 6 covers the move from pouch to left hand and tether to right hand. Start Shot 7 with both grips established, the pouch empty, and no second punch at the hip. The tool retracts on its tether as the shot ends.
- **CAR 03** and its forward arrow retain their orientation. Reverse views are redrawn, not mirrored.
- Character identity colors: deep-teal coat, amber scarf, charcoal gloves. Lighting may shade these materials but may not turn the coat red or the scarf green.

## UI quota usage

All screens share one restrained visual language. The manifest tap introduces one corner readout; a maximum of one modal panel may appear at a time.

| UI type | Use | Preceding physical action | Narrative job |
|---|---:|---|---|
| Party / roster | Shot 1 only | Conductor taps the wall manifest | Shows CONDUCTOR present and PASSENGER absent; establishes the empty role |
| Tutorial | Shot 2 only | Conductor unhooks the hand punch | Displays “PUNCH AT LAST STOP”; establishes restraint, not a new control mechanic |
| Inventory | Shot 4 only | Conductor opens the left ticket pouch | Confirms one ticket and prevents a duplicate-prop ambiguity |
| Save | Shot 6 only | Conductor pulls the mechanical save lever | Confirms that the newly revealed route has been committed |
| Dialogue / message / notification | 0 | None | The ticket and seat already explain the change |
| Persistent corner readouts | 1 at a time, Shots 1 and 5 | Manifest tap, then selector turn | Confirms the current route state |

No additional modal UI appears in Shots 3, 5, 7, or 8.

### Route status without a progress meter

The corner readout shows observable states, not invented percentages:

- **Shot 1:** after the manifest tap, show `ROUTE: LOOP`.
- **Shots 2–4:** hide the readout; close-ups and the absence hold stay clean.
- **Shot 5:** reveal the drawn extension first, then show `ROUTE: DAWN`.
- **Shot 6:** clear the corner readout. The lever click earns a brief `ROUTE SAVED` confirmation inside the single save panel.
- **Before Shot 7:** clear all UI. The punch and the occupied seat need no numerical confirmation.

Each new state confirms a change the audience has already seen.

## Time, landmarks, and color temperature

- **Single time anchor:** The booth clock reads **00:17**. No other clock introduces a conflicting story time.
- **Landmark 1:** A depot window with three arches.
- **Landmark 2:** A twin-signal gantry whose left lamp is cracked.
- **Landmark 3:** A keyhole-shaped tunnel mouth.

These landmarks establish direction and progression without adding extra clocks or maps.

| Range | Temperature and sources | Function |
|---|---|---|
| Shots 1–3, 0–12 s | Cold blue exterior; small amber practical lamps | Routine, distance, and absence |
| Shots 4–6, 12–24 s | Cold shadows mixed with expanding amber from the opened console | Discovery and commitment |
| Shot 7, 24–28 s | Pale cyan pre-dawn with a brief amber accent at the punch | Decisive action without premature warmth |
| Shot 8, 28–32 s | Warm dawn through the window; teal and amber identity colors retained | Rest and release |

## Sound-hit sync moment

Assume an isolated percussion onset at **26,480 ms** in Shot 7. This is an illustrative input for a frame calculation.

- The punch closes and the two holes appear on the nearest 24 fps frame, at **26,500 ms**.
- Frame 636 (numbered from zero) starts at 636 ÷ 24 = 26.500 s. The visual offset is **+20 ms**. The previous frame starts at 26.4583 s, about 21.7 ms early.
- The highlighted word **“doorway”** targets a vocal entrance at 26,500 ms and appears at 26,625 ms, exactly three frames later: a **+125 ms** offset, within the 0.3-second lyric-sync limit.
- The ticket recoils by two base pixels; the whole camera does not shake merely to manufacture impact.

In production, confirm the hit by listening and inspecting the waveform. Check the vocal cue separately.

## Mini shot table

| Shot | In-Out (s) | Lyric | Shot size | One action | Lyric text placement / highlighted word | UI | Sound hit | Exit transition |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000–4.000 | “Midnight keeps my coat awake” | Wide | Conductor taps the wall manifest | Lower left; **Midnight** | After the tap: party/roster panel and ROUTE: LOOP | Manifest tap/percussion @ 1,120 ms | Hold the readout, then cut to the tool |
| 2 | 4.000–8.000 | “One blank ticket, one last brake” | Close-up | Conductor unhooks the hand punch | Lower right; **ticket** | Tutorial after unhooking; no corner readout in close-up | Metal click @ 5,240 ms | Amber grip becomes a wipe edge |
| 3 | 8.000–12.000 | “No one waves from carriage three” | Locked medium wide | None; hold the empty seat | Upper right negative space; **No** | None; absence hold stays clean | None; preserve the empty hold | Hard cut from the still seat plate to the pouch |
| 4 | 12.000–16.000 | “All my pockets count the dark” | Insert | Conductor opens the left ticket pouch | Bottom center; **dark** | Inventory after the pouch opens; “3B” visible on the ticket | Pouch clasp @ 13,600 ms | Pouch flap wipes downward |
| 5 | 16.000–20.000 | “Under ink, a line runs free” | Reverse wide | Conductor turns the route selector | Upper left; **line** | No modal; ROUTE: DAWN after the extension is revealed | Selector clack @ 18,400 ms | Hand-inked line becomes a horizontal wipe |
| 6 | 20.000–24.000 | “Save the spark, save the spark” | Medium | Conductor pulls the save lever | Lower right; second **spark** | Save panel after the pull; brief ROUTE SAVED | Lever/downbeat @ 22,160 ms | Punch-shaped silhouette wipe |
| 7 | 24.000–28.000 | “Punch a doorway through the blue” | Close-up | Conductor punches the ticket | Upper left; **doorway** | None; all UI cleared before the punch | Onset @ 26,480 ms; contact frame @ 26,500 ms | Match cut from dark punch holes to dark window corners |
| 8 | 28.000–32.000 | “Morning finds a seat for you” | Locked medium wide, matching Shot 3 | Conductor settles into 3B with the punched ticket face-up on their lap | Lower center; **Morning**, then text clears | None; UI already withdrawn before Shot 7 | None; leave dawn ambience unaccented | Hold the ticket and filled seat, then fade |

### Shot-card examples

The table above is the edit map. These two sample cards show how to document a risky transition. Complete a card for every shot in production.

- **Shot 6.** The conductor commits to the route. Frame the lever in profile at chest height, with the right hand on its handle and the map behind it. The near lever arm sweeps down over the lower frame. Keep the grip visible through the click, allow time to read the confirmation, then clear the UI. The arm covers both hands at 23.958 s. Keep the ticket in the left pouch until coverage.
- **Shot 7.** The punch makes the decision irreversible. At 24.000 s, reveal the same dark shape as the near punch handle in a locked insert. Keep the ivory ticket between the near jaw and the fingers behind it. The left thumb stays below both guides, the right hand closes the tool, and the coral corner remains upper right. Cut to the seat only once both holes read.

### From the shot table to individual frames

This is an illustrative timing plan for Shot 7. The audio and artwork remain unverified. At 24 fps the eight four-second shots have boundaries 0, 96, 192, 288, 384, 480, 576, 672 and 768. Shot 7 owns [576,672). Shot 8 owns [672,768). The last frame of the film is 767.

Use conductor master M1 and a registered hand insert. Keep the patched left thumb below the guides with the far fingers behind the ticket. Keep the right hand on the punch. The paper stays with the left hand throughout. The hole state changes once.

| Shot / action | Exposure / cel | Action [a,b) | Hold | Global [start,end) | Visible state |
|---|---|---|---:|---|---|
| 7 / PUNCH | 01 / P0 | [0,4) | 4 | [624,628) | Brace the tool, guides open to view |
| 7 / PUNCH | 02 / P1 | [4,10) | 6 | [628,634) | Compress the handle, both grips fixed |
| 7 / PUNCH | 03 / P2 | [10,12) | 2 | [634,636) | Jaw nearly closed, ticket unpunched |
| 7 / PUNCH | 04 / P3 | [12,15) | 3 | [636,639) | Jaw closes, two holes appear |
| 7 / PUNCH | 05 / P4 | [15,19) | 4 | [639,643) | Two-pixel recoil, ticket stays in the grip |
| 7 / PUNCH | 06 / P5 | [19,24) | 5 | [643,648) | Jaw opens, both holes remain |

The insert holds the prepared grip on [576,624). PUNCH begins at local 48. Its contact is action frame 12, shot-local 60, global 636. The highlighted word enters at global 639, independently of contact. During [648,672) retract the tool on its tether and keep the two holes readable. Carry that state into the lap view at 672. No interface crosses this cut.

- V3 evidence to request includes frames 635, 636 and 637. Reject early holes, a moving grip or a duplicated tool. The film still has 768 frames if the three-frame contact hold changes. Rebalance the surrounding exposures within the approved cut.
- V4 evidence includes 671, 672 and the final hold through 767. Verify the transition preserves the punched state, watch side and audio tail.

### Review the performance and the edit

Compare Shots 3 and 8 with the sound muted and the text hidden. A viewer should be able to identify the formerly empty seat, the conductor taking it and the punched ticket. If the lap is hidden, adjust the elbow and sightline before adding an explanatory insert. Keep the matched framing so the change reads.

For Shot 7, compare 635–637 for the hole state. Play 624–647 to judge the squeeze, recoil and recovery. The final hand position alone cannot show whether the punch moved under load. If the thumb hides a hole only during recoil, repair P4 and inspect the transition into P5. Reuse the carriage layer if its inputs are unchanged.

The contact at 636 and word at 639 have separate illustrative targets. Neither calculation verifies a line onset or the audio alignment of a completed export. Under delegated review, keep all four groups planned here until those previews exist.

### Four validation groups

All four are **planned**. The calculations above do not establish a pass.

| Group | Evidence to request | Reject if |
|---|---|---|
| V1 — Motif payoff | Matched close-ups just before and after the Shot 7 punch, plus the Shot 8 hold | The grip, scale, or corner shifts between close-ups, the two holes disappear, or UI obscures the payoff |
| V2 — Absence/presence or matched continuity | Matched Shots 3 and 8 and the four-second empty hold | The seat plate or window drifts, the hold is shortened, or the seated figure floats |
| V3 — Contact or transfer | Step through the Shot 6–7 transition and punch with sound. The punch replaces a pickup test because the transfer is offscreen | A tool is duplicated, contact is obscured, or the holes open on a different frame from the planned contact |
| V4 — Identity and ending timing | Shot 8 with its complete sound tail | The watch or patched thumb changes sides, the carriage arrow flips, or the cut interrupts the final hold |

## What to copy

Copy the **structure**:

- Set up a motif and pay it off in a changed physical state.
- Withdraw UI so the climax can work as an image.
- Revisit a location for new information.
- Hold absence long enough to register, then match the camera when filling it.
- Give props origins, destinations, and continuity rules.
- Show the cause of each UI panel before it appears.
- Let readouts confirm states the picture has already revealed; never invent a percentage without a denominator.
- Use color-temperature sections to support narrative progression.
- Derive sync from the waveform and record frame-quantization error.
- Validate risky shots before rendering everything.

## What not to copy

Do not copy the **surface details** by default: the conductor, train, paper ticket, lyrics, DAWN label, palette, 00:17 anchor, route-status wording, timecodes, 32-second structure, 320×180 canvas, or individual transitions. Replace them with decisions motivated by your own authorized audio, lyrics, characters, format, and rendering route.
