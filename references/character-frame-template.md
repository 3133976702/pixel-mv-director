# Character Frame Template

Use this sheet for one character, view and action at a time. A **cel** is one distinct drawing or source image. An **exposure** is the span of delivery frames that shows it. A cel may appear more than once. Copy only the sections the shot needs.

## 1. Character master and action brief

| Field | Decision |
|---|---|
| Shot / character / master revision | [SHOT] / [CHARACTER] / [APPROVED MASTER ID OR PENDING] |
| Approved visual set | [LOOK, REVISION, A AND C OR EQUIVALENT, VIEW-SPECIFIC LOCKS] |
| Source and rights | [SUPPLIED DRAWINGS, AUTHORIZED CLIP, OR OTHER APPROVED SOURCE] / [STATUS] |
| View and identity | [FACING, SILHOUETTE, HEAD-TO-BODY RATIO, PALETTE, LIGHT, ANATOMICAL MARKERS] |
| Logical canvas | [W × H AT 1×] / [REST HEIGHT] / [FIXED ROOT X,Y] / [GROUND Y] |
| Action envelope | [MAXIMUM REACH AND PADDING ON EACH SIDE, INCLUDING HAIR, HANDS AND PROPS] |
| Action ID and placement | [ACTION] / [SHOT-LOCAL START] / [DURATION IN OUTPUT FRAMES] / [FPS] |
| Playback and exit | [ONE-SHOT, CYCLE OR PING-PONG] / [FINAL HOLD, NEXT ACTION OR CUT] |
| Movement | [WORLD PATH AND CAMERA PATH] / [FOOT, SEAT OR HAND CONTACT INTERVALS] |
| Acting intention | [WHAT THE CHARACTER NOTICES] → [DECISION] → [VISIBLE CONSEQUENCE] |
| Motion order | [LEADING LANDMARK AND FRAME] / [LOAD-BEARING POSE] / [LAST PART TO SETTLE] |
| View / mask / count | [VIEW ID] / [WHICH EDGE CAN COVER THE HAND] / [EXPECTED ACTOR AND PROP IDS] |
| Prop and layers | [SOURCE → GRIP → DESTINATION] / [BACK-TO-FRONT ORDER AND WHEN IT CHANGES] |
| Evidence | [MASTER, CEL STRIP, MOTION PREVIEW OR PENDING] / [V1–V4 AS APPLICABLE] |

Read the master at the actual display size. Use a single approved character design, with separately registered views and close-ups as needed. A scale change for an insert must be deliberate. Attach the same approved visual reference to each new action when the production tool supports reference input. Specify the exact pose change and what must stay fixed. Return to the approved master for each correction so small deviations do not accumulate.

For an existing clip, select one clear take per action and record its source indices or presentation times. For supplied sheets, record the cell order, margins and gutters, then check for spills before slicing. Preserve a raw copy. Keep the chosen cel order independent of atlas packing. An image showing a grid of poses still needs a timing pass.

### Cast art review

For **5 Japanese Fighter Pixel** or a mix using its characters, record the neutral height in heads, the hair and eye shapes, separate near and far hand silhouettes, the loaded knee and planted heel and toe. Redraw the hands for anticipation, contact and recovery. Compare the active pose with effects hidden, then inspect it in the actual location. See `references/art-direction.md` for the style recipe.

For a detailed side-view lead, compare a face crop, the full figure at the final scale, and a composite against the approved sample. Compare the profile with front and three-quarter views where needed. Show an idle and an action with different lines of force. Check hair silhouette, eye direction, jaw, hand shape and fold compression at a bent elbow. A limb guide or a single rigid drawing is a blocking aid. Refine the final pixel clusters around the joints and check the moving silhouette against the actual scenery. Return to the sample review if a solution changes the approved look.

### Reusable action brief

Adapt this to a drawing task or an available animation tool. Supply the real reference image separately. Use an approved source clip or drawings directly when they already exist.

```text
Create one action for [SHOT / CHARACTER / ACTION] from approved master [ID].
Keep [IDENTITY MARKERS], [FACING], [VIEW], [BODY SCALE] and [LIGHT] fixed.
Use [CELL SIZE] with root [X,Y], ground [Y] and clearance [L,T,R,B].
Show [ENTRY] → [PREPARATION] → [CONTACT] → [TRANSFER] → [EXIT].
Let [GAZE, TORSO OR HAND] lead because [MOTIVE]. Delay [FOLLOW-THROUGH].
Keep [GRIP] registered through [RANGE]. Show [DESTINATION SUPPORT] before release.
The planted [SUPPORT] stays at [WORLD POINT] during [RANGE].
At [EVENT], [PROP] moves from [SOURCE] to [RECEIVER] with [LAYER ORDER].
Allow [LOCAL MOVEMENT]. Preserve [ASYMMETRIC DETAILS] in every pose.
Output [REGISTERED DRAWINGS OR ONE ACTION TAKE] with [ALPHA OR KEY PLAN].
Keep camera motion, text, shadows on the ground and effects on separate layers.
```

For a clip, inspect the actual return for camera drift, cropped limbs and identity changes. Extract the useful poses and retime them to the approved exposure sheet. A clip’s nominal frame rate does not determine the delivery cadence. For a keyed background, choose a color absent from the character and inspect the matte around hair and fingers.

### Give the movement a reason

Pick a single intention that someone could read with the captions hidden. Block it in silhouette at the final screen size. Test the extremes before spending time on in-betweens. A quick catch may lead with the hand. A hesitant reach may lead with the eyes, then a weight shift and a delayed hand. Use the order that fits the character. Avoid starting every joint on the same frame by default.

| Phase | Visible decision | What to inspect at speed |
|---|---|---|
| Notice and prepare | Gaze finds the target or shoulders brace for contact | The reach fits without stretching the arm or losing foot or seat support |
| Approach | The elbow opens and the wrist turns to match the grip | The palm arrives on the correct side. The hand clears the sleeve, face and foreground |
| Touch and take weight | The open hand makes contact before the fingers bear the load | The object stays supported until the load changes hands or leaves the surface |
| Carry and settle | The elbow draws in. A loose edge, ribbon or bloom trails the wrist | The contact point stays fixed. Only the free end lags. Weight settles into the supporting foot or seat |
| Release or exit | The destination takes the load before the fingers open, or the exit pose carries into the next shot | No floating frame, second copy or unexplained reset after a cut |

These phases describe one action. Omit phases that happen offscreen and specify their resulting state. A long hold can communicate reluctance. Verify that shortening it changes the reading before adding another gesture.

## 2. Exposure sheet

Use zero-based, end-exclusive action frames [a,b). The first frame of the action is 0 even when the shot starts later in the film. Use one row per exposure and separate rows for repeated visits to a cel. Positive holds equal b − a. Every action frame belongs to exactly one body exposure.

| Occurrence | Cel / source index | Phase | [a,b) / hold | Root travel / support | Hands, prop owner and depth | Event ID and exact action frame |
|---|---|---|---|---|---|---|
| [01] | [CEL ID / SOURCE] | [POSE CHANGE] | [START,END) / [COUNT] | [DELTA AND PLANT] | [GRIP POINT, OWNER, LAYERS] | [CUE AT FRAME OR NONE] |

Use the same shot, action and event IDs in `references/timeline-template.md`. For a shot starting at global frame S and an action starting at shot-local frame B, an event at action frame a lands at G = S + B + a. Place a single-frame event inside its exposure. Keep persistent state, such as a held object, through every following frame until its next change.

### Worked one-shot — picking up a flower

Illustrative values only. A 24 fps insert uses master M1, action LIFT and a 64×64 cell with a fixed root at (32,58). The camera is locked. The stem rests on a ledge. The right hand approaches from screen left. The flower is a separate layer with a marked grip point below the bloom. The shot starts at global 240 and the action starts at local 6.

| Occurrence | Cel | Phase | [a,b) / hold | Hand and support | Owner and drawing order | Event |
|---|---|---|---|---|---|---|
| 01 | F0 | Prepare | [0,3) / 3 | Open fingers, wrist above ledge | Ledge supports stem | — |
| 02 | F1 | Reach | [3,6) / 3 | Elbow leads, palm approaches stem | Ledge, hand behind stem | — |
| 03 | F2 | Close | [6,8) / 2 | Index finger curls behind stem, thumb touches in front | Ledge still supports stem, no lift | TOUCH at 6 |
| 04 | F3 | Lift | [8,10) / 2 | Pinch closes, stem clears ledge by one pixel | Right hand owns the only stem, far finger → stem → thumb | LIFT_OFF at 8 |
| 05 | F4 | Carry | [10,14) / 4 | Elbow draws back, bloom clears cheek | Same grip, bloom trails the wrist slightly | — |
| 06 | F5 | Settle | [14,18) / 4 | Wrist settles, shoulders relax | Hand holds stem through the exit | — |

This uses six drawings over 18 output frames. LIFT_OFF is shot-local 14 and global 254. At 253 the ledge still supports the flower. At 254 and 255 the hand supports it. Inspect these frames and the carry at normal speed. Keep the source copy hidden after lift, including at the next cut. The sound is **pending** until checked. If the confirmed hit changes, adjust anticipation or placement and update the exposure sheet.

For a handoff, keep one prop and two contact points during the shared grip. Transfer control to the receiver only when the receiving fingers close. Release the giver’s fingers afterward. For a set-down, make the destination support the prop before opening the hand.

**Two readings of the same lift.** For a tentative pickup, use the preceding six local frames for a glance toward the stem and let the wrist hover through F0. For a decisive pickup, give the preceding shot the glance and use F0 to commit the shoulder toward the ledge. Both versions keep the stem on the ledge through global 253, transfer at 254 and settle through F5. The change is visible before the hit. Do not shift the measured hit to buy anticipation.

**Repair a stiff grip.** If the whole flower follows the hand before F3, isolate its layer and leave its origin on the ledge through F2. If the stem appears to pierce the thumb during F4, compare the grip coordinates and the far-finger → stem → thumb order. Fix the depth mask when coordinates agree. Re-register the palm and stem when they drift. Let the bloom bend around the held stem without sliding through the fingers. Check the entire pickup in motion and inspect the next shot’s entry pose.

## 3. Action choices

| Action | Useful phase order | Playback and check |
|---|---|---|
| Breathing or glance | Rest → inhale or gaze shift → settle | A small cycle can use 0,1,2,1. Avoid doubled endpoints. Offset hair and fabric slightly. |
| Walk | Near contact → down → passing → rise → far contact → down → passing → rise | Repeat the full cycle with alternating leads. Keep a support foot on the ground. |
| Run | Contact → compression → push-off → flight, then change lead | Allow a real airborne interval. Check the last-to-first seam at speed. |
| Reach, grip or release | Prepare → approach → contact → load transfer → recover | Play once. Hold the result or cut to an explicitly matched pose. |
| Sit or stand | Shift weight → change support → settle | Mark seat, foot and hip contacts. Keep the supporting surface fixed. |

NEAR and FAR describe camera depth. Accessory sides remain anatomical. For travel, choose a stride distance D in base pixels per **full** cycle. Drive phase from distance along the ground, `(distance / D) mod 1`, or author matching root offsets. Measure movement before camera subtraction. Stop advancing the gait when motion stops. Keep the phase across a continuous cut. Never reverse a walk to construct its other half.

## 4. Registration, export and review

1. Record coordinates in logical pixels from the cell’s upper left, with y increasing downward. Use one shared scale and root for the action. For uniform crop origin C and scale k, the transformed root is (root − C) × k. Padding on the left or top moves that root by the same amount. Preserve intended bob, crouch and flight. Avoid per-frame fitting to visible bounds.
2. For each cel, mark support and grip landmarks relative to its cell. A planted foot stays fixed in world space while the body travels. If a held cel slides during a pan, match its travel to the support interval or draw an extra passing pose. For a translated prop, its origin is hand grip minus prop grip in the same coordinates. If it rotates, rotate the grip offset about its pivot too. Draw the far fingers, prop and near fingers in depth order. Snap the final placement to the logical grid after camera motion.
3. Preserve the master palette, outline width and transparent edges. Inspect against light and dark fields. Use hard alpha for a strict pixel style and nearest-neighbor integer enlargement on the verified grid. Widen the shared cell if the action needs room. Redraw a clipped limb if the source lost it.
4. If producing assets, provide registered transparent frames or a mapped atlas, the master ID, cell dimensions, root, exposure order, events and source mapping. Keep body, prop and effects separable. For plans, identify required assets without claiming files exist.
5. Review a 1× strip and adjacent-frame overlays with ground and grip marks. Play in place, then over the actual camera path. Inspect first, peak, contact ±1, recovery and seam. Check for accessory flips, noisy edges, changing scale, duplicated props, sliding feet and skipped support. Repair a faulty registration or hold before redrawing an otherwise good cel.

For a motion review, record the full action interval at playback speed, the contact strip and the next support or exit pose. If a track is available, sample planted feet in world space and a rotating grip in the prop’s local coordinates. A static contact strip alone cannot establish a natural trajectory. Record a suspected slide separately from a confirmed depth error. Use the optional track format in `references/quality-checks.md`.

| Shot / action / revision | Frame range | Observed issue | Pose, registration, timing or compositing fix | Evidence / retest status |
|---|---|---|---|---|
| [ID] | [GLOBAL AND LOCAL] | [OBSERVATION OR UNVERIFIED] | [SMALLEST CHANGE] | [MATCHED PREVIEW OR PENDING] |
