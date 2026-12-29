# Location design, camera and art review

Use one sheet per recurring place. Cross-reference the shot and action IDs already in the storyboard. Bring forward the actual approved sample IDs from `references/art-direction.md`. If the user only requested a plan, keep all unseen tests marked planned.

## Location card

| Field | Decision |
|---|---|
| Location / approved set / shots | [ID, REVISION, STILLS, SHOTS AND RETURN] |
| Place and story | [WHAT HAPPENS HERE, WHAT CHANGES WHEN WE RETURN] |
| View | [GRID, HORIZON, CAMERA ANGLE, GROUND SLOPE, EYE LINE, CONTACT LINE] |
| Scale reference | [LEAD HEIGHT AT THIS DEPTH / DOOR, STEP OR BENCH HEIGHT] |
| Focal route | [FIRST READ → ACTION → CONSEQUENCE, QUIET SPACE FOR THE LYRIC] |
| Character path | [ENTRY, EXIT, FOOT CONTACTS, OCCLUDERS AND SAFE CLEARANCE AROUND HEAD AND HANDS] |
| Light | [SOURCE POSITION, DIRECTION, BLOCKERS, CONTACT AND CAST SHADOWS, BOUNCE] |
| Revisit | [MATCHED LANDMARK, STATE CHANGE, NEW VIEW OR REASON TO HOLD] |
| Rejection tests | [TWO OBSERVABLE FAILURES AND THE SMALLEST FIX] |

### Build depth before texture

Sketch a small grayscale version with the actor path marked. Remove cast and type for a second look. The route through the space, the light direction and at least one memorable landmark should remain clear. Inspect the same frame at native scale for disconnected specks, accidental tangencies and visibly repeated texture. Keep silhouettes meaningful even when colors are close.

Use only the layers a scene needs. A compact interior may need just a wall, a floor and a doorway. Populate the table with real assets and camera responses. The ratios below are examples for a lateral move only.

| Plane | Construction and animated detail | Example shift when camera moves +20 px |
|---|---|---:|
| Sky | Open bright area, shaped cloud banks and a distinct horizon. Break long bands with cloud edges and atmospheric color changes | 0 |
| Distance | Offset hills or roof lines, subdued shadow range and minimal internal contrast | −3 |
| Middle distance | Asymmetric groups of trees, buildings, bridges or a sign that locates the return | −10 |
| Action | Registered feet, ground texture in perspective, prop supports and all contact shadows | −20 |
| Foreground | A close branch or post that crosses briefly without hiding the decisive pose | −28 |
| Atmosphere | Place mist, particles, rays and weather at their actual depth with appropriate masks | By depth |

For a simple track, project each stationary landmark from its world position minus camera travel × that layer's ratio. Subtract the same travel from the foot and its ground contact. Round after projection. Use sufficient painted margins to avoid revealing empty borders. In a true 3D camera use the engine projection directly. A locked shot can hold all planes. Motion of leaves or a passing character cannot establish camera movement.

### Make the place specific

- **Forest.** Group trunks into uneven near, middle and far masses. Design branch forks, exposed roots, gaps, different crown profiles and clusters of shade. Let one opening follow the action. Move leaf groups with a related wind phase. Avoid identical circular crowns on equally spaced poles.
- **Town.** Draw connected paths, steps, overhangs and receding side walls. Vary the silhouette and use of each building. Place accents at a lived-in threshold, repair, stall or waterline. Remove fine detail behind the lead’s face. Leave the distant block quieter than the route.
- **Weather.** Mist compresses distant contrast. Rain stops at eaves and stays beyond glass. Snow collects on upward-facing planes. Dusk casts long shadows. A lamp affects nearby edges and the ground. Trace reflections to water and wet masks. A flash should change the receiving surfaces as well as the emitter.
- **Repetition.** A locked return can make a changed state obvious. A second visit from a new angle must respect the established landmarks and direction of light. Comparing two distinct frame hashes cannot demonstrate a new idea.

## Camera record

For a promised move, identify fixed architectural or terrain details. Names such as “slow push” are insufficient on their own. Record where at least two landmarks should appear at the start, middle and end of the move on the analysis grid. Inspect the exported frames at the same times. Avoid faces, moving water, foliage, subtitles and occluding wipes as trackers.

| Shot / global frames / grid | Intended action | Landmark A and B | Planned screen positions | Observed positions / source | Decision |
|---|---|---|---|---|---|
| [ID / F0, FM, F1 / W×H] | [LOCK, PUSH, PULL, TRACK, TILT OR CUSTOM] | [NAME / PLANE] | [THREE XY PAIRS EACH] | [MEASURE FROM DECODED CLIP OR PENDING] | [RESULT / REVISION] |

- A push generally increases the separation between two stationary points on the same plane. A pull reduces it. Test the projected path at the actual pivot. A crop held for the entire shot only changes framing.
- A rightward track shifts stationary scenery left. Nearby objects usually move farther than distant objects. A pan rotates the view and may lack this depth shift. Test the intended projection. A tilt or crane needs vertical displacement relative to a fixed landmark.
- Check that the animation consumes the camera track at render time. Inspect at speed for jitter, edge reveals, mask drift and doubled scrolling. A lock is a valid choice when deliberate. If the schedule and render disagree, fix the camera or revise the plan transparently and recheck.
- Optional `scripts/camera_check.py` tests sampled positions on local exports. See `references/quality-checks.md`. Use a visual overlay or marked frame strip when matching is ambiguous.

## Three art checks inside V1–V4

The user's opening image approval concerns the look. Use the same stills for comparison when available. Make motion tests after the cut checkpoint, then assess them before scaling the work. A single 5–10 second excerpt can cover several tests. A very short source can use the entire clip.

| Test | Inspect at native size, phone size and in context | Reject if | Link to existing checks |
|---|---|---|---|
| Cast | Relevant front, profile or three-quarter views, face and grip detail, idle to movement and hardest pose | Eyes disappear, limb lengths jump, grip merges into the chest or the character slides during a plant | V3 contact, V4 identity |
| Environment | Empty location, alternate key or night setup when present, hardest material or depth problem, effects off and on | Repeated stamps dominate, depth collapses, weather crosses a mask or light has no visible cause | V1 motif, V2 matched place |
| Composite | One played excerpt with sound and final camera, plus a strip at a cut and contact ±1 | Lead vanishes into the scenery, glow eats facial detail, a move is absent, hands clip, shadows float or text jumps | V1–V4 as appropriate |

| Test / revision | Approved reference | Actual stills or motion / frames | Specific finding | Result, owner and retest |
|---|---|---|---|---|
| [CAST, ENVIRONMENT OR COMPOSITE] | [SET / IMAGE] | [OBSERVED EVIDENCE OR PENDING] | [VISIBLE RESULT, OPEN WARNINGS] | [PLANNED, BLOCKED, FAILED, PASSED OR N/A WITH REASON] |

Only inspected evidence can pass. Record an engine advisory separately from a visible defect. For each warning, describe the affected region and how it looked in the final composite. An early handoff, a successful decode and a perfect cue score cannot approve art. If the approved look cannot be preserved, return to the affected sample and request review before expanding that design.

## Worked test · the water steps

At dusk, a courier waits at the last ferry stop. Her sleeve and satchel merge into the rafters of a shop. Keep the warm shop light but move the roof silhouette above the head. Preserve a strip of cool open water behind the raised hand. Give the wet stair a broken amber reflection. Check the register of the boot against the step during the reach. The evening return keeps the bell rope but reveals a folded note where the boat used to be.

For a five-second rightward track, the near post crosses farther than the distant lintel. A fixed post, a fixed lintel and a moving courier would show subject motion only. Measure both landmarks from the export. If the post crosses the hand on the grip, change the camera start or move the post before relighting the scene. The note becomes readable before the lyric enters. All observations in this example are illustrative.
