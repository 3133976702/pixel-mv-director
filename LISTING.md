# pixel-mv-director — Director-First Workflow for Pixel-Art Lyric Videos

**Your pixel MV looks good frame by frame — but does the ending mean anything?** Turn timed lyrics into a shot-by-shot directing plan, test the riskiest scenes before full production, and give your agent concrete revision instructions.

## Description

`pixel-mv-director` is a portable directing workflow for pixel-art lyric videos. It helps you write a shot-by-shot director’s cut, decide what to test first, and tell an editor exactly what needs fixing. Version 1.3 starts new productions with a choice of visual directions and a review of actual project stills before the full cut.

**Example directing decision:** Establish an empty train seat at 8 seconds. At 28 seconds, return to the same framing. The conductor now occupies the seat, with a punched ticket face-up on their lap. Remove the interface and let the audience recognize what changed. The included fictional worked example shows how to specify and validate that payoff.

The workflow emphasizes decisions that are often left too late: a core motif with a payoff, a location that reveals new information on a second visit, an absence/presence comparison when the story calls for it, prop continuity, character identity colors, UI triggered by visible events, planned exits, and sound cues checked by ear and against the waveform.

It is agent-neutral and renderer-neutral. Use it with an agent that can render and inspect its own work, or use the storyboard and critique briefs with a text-only model while production happens elsewhere.

## Who it is for

- Creators directing a pixel-art lyric video through an AI-assisted workflow.
- Directors, editors, musicians, and small teams who want a shot list that can survive production and revision.
- Agents or collaborators that need explicit instructions for motif, continuity, UI, lyric placement, sync, and validation.
- Users comparing different rendering routes without wanting the creative plan tied to one engine.
- Reviewers who need specific, shot-numbered defect reports instead of general visual feedback.

## Who it is NOT for

- Anyone looking for a one-click music-video generator.
- Anyone expecting a bundled rendering engine, pixel-lighting engine, asset pack, music, or generation credits.
- Anyone expecting the purchase to clear music, lyric, or asset rights.
- Anyone wanting an engine-specific tutorial rather than a portable directing workflow.
- Anyone seeking guaranteed audience growth, sales, render quality, or unattended results without review.

## What is included

- **`SKILL.md` workflow:** The six-step director-first process, production rules, review gates, and acceptance criteria.
- **`references/storyboard-template.md`:** A storyboard template with project settings, a shot table, shot cards, continuity checks, UI budgets, a cue log, and four validation groups.
- **`references/prompt-templates.md`:** Copy-paste briefs for full production, storyboard/review-only work, and batched revisions.
- **`references/character-frame-template.md`** — A character master and exposure sheet with grip, gait, loop and pose checks.
- **`references/timeline-template.md`** — A frame budget and event map with optional JavaScript and Remotion examples.
- **`references/example-case.md`:** A fully fictional worked example showing how the decisions fit together.
- **`references/quality-checks.md` and `references/qc-example.json`** — A guide and synthetic test for the optional checks, with a manual review path.
- **A bilingual offline selector** with six original illustrations showing five preset looks and a custom mix. Copy your choices into the agent chat.
- **Art direction and scene worksheets** for character, location and composite trials, landmark movement and lighting.
- **`scripts/`** — Four metadata checks, a combined runner, landmark tracking for local exports, labeled frame strips and a four-image review sheet.
- **`README.md` and `LISTING.md`** with setup guidance and product scope.

The worked example is documentation, not a ready-made video or asset pack.

## What you need

- **Planning** — Start with a text-capable agent, a concept, a duration, and any available lyrics or timing. Unmeasured cues stay provisional.
- **Review** — Supply the draft or frames. Motion and audio checks require suitable media and inspection tools.
- **Production** — Provide authorized audio, lyrics, fonts, and other assets, plus a timing source or a way to prepare one. Choose a separate rendering route and allow time for review. Keep approval of the cut, four validation groups and revisions, or explicitly delegate routine creative reviews.
- **Project samples** — Your own image-capable tools, renderer or authorized artwork. Any associated generation costs are separate.
- **Optional checks** — Python 3.9+ for metadata. The review board uses Pillow 9.1+. Contact sheets use Pillow and FFmpeg 5.1+. Video landmark measurements use NumPy 1.20+, FFmpeg and FFprobe.

## Important scope statement

This is a **directing workflow**. It does **not** include a rendering engine, a pixel-lighting engine, music, lyrics for your production, stock assets, hosted computation, or AI generation credits. It does not render a video merely by being installed. Output depends on your inputs, agent, tools, review, and rendering route.

## FAQ

### Does it render video by itself?

No. It organizes analysis, direction, validation, revision, and delivery. A capable executing agent and a rendering route can carry out the production instructions; a text-only agent can produce shot plans and critique written material.

### Which agents and renderers work?

Use the files with an agent that accepts local skills or paste the relevant instructions into a text-capable agent. Automatic discovery and media access vary by host.

The workflow is not tied to a renderer. Possible routes include Canvas, WebGL, Remotion, Unity, Godot, custom code, other frame-sequence workflows, or a separately obtained pixel-lighting engine such as pixelcore. These are options, not bundled dependencies or guarantees of compatibility with your particular setup.

### Do I need to code?

Not for storyboard development, reference analysis, or critique. Production requirements depend on your route: custom/browser workflows may need code, while other environments may use scene or node setups. An agent may be able to generate implementation code, but you still need to run, inspect, and revise it.

### Can I plan individual character frames and music cues together?

Yes. A worked flower pickup shows which drawing is visible, who supports the stem and when the character lifts it off the ledge. Each event has a frame in the action, the shot and the full edit. Both worksheets work without extra skills. The optional code examples need your own project and media. The selector contains illustrative character studies. Production sprites and automatic animation services are outside the package.

### Can I see the look before the agent makes the film?

Yes, on a host that can render or generate images. Choose Arcade Pixel, Oriental HD-2D, Cinematic HD-2D, Hybrid Pixel, Japanese Fighter Pixel or Custom Mix. Choose character, scenery and lighting separately if you like. The agent then presents a lead study, empty location, interaction and mood frame for your project by default. Request revisions by letter. Approve the set before the cut and motion tests. These two decisions stay with you in all production modes. The illustrated selector works offline and does not itself generate or send art.

### Can I reduce revision costs or hand off routine decisions?

After sample approval, interactive review keeps you at the checkpoints. Autonomous review lets you delegate those decisions to a capable agent that records its evidence. Economy can work with either. It prioritizes short motion tests and reuses unchanged layers when the renderer supports it. Results depend on your tools and project. No saving or first-pass acceptance is guaranteed.

### What can the checks actually detect?

They compare supplied shot ranges, actor and prop counts, layer states, motion samples and timing measurements. For example, an extra person in a draw log or a mistimed contact frame can be flagged. Check the original video for clipping, natural movement and legibility. Listen to verify vocal onsets. The tools do not recognize lyrics or automatically approve the video. Matching expectations alone leave continuity unverified. A separate observation log is required. Optional landmark measurements compare planned positions with decoded footage and flag ambiguous matches for review.

### Can I use it for vertical video?

Yes. Set the aspect ratio and safe areas before storyboarding, choose an appropriate vertical base canvas, and compose for that frame. The workflow does not treat vertical delivery as a center crop of an approved landscape edit.

### What about music rights?

You are responsible for permission to use the audio, lyrics, and other assets. No music is included. Purchasing this skill does not grant synchronization, recording, lyric, font, stock-asset, or reference-image rights.

Identify AI-generated contributions accurately and follow applicable disclosure rules. This skill grants no rights to training inputs or generated output.

### Does the package include reference videos or a finished MV?

No. The example is written documentation. Use your own authorized references to study composition, timing, lighting changes, and transitions. Do not copy protected characters, lyrics, logos, assets, or shot sequences.

## Pricing


The launch price covers the English workflow, three reusable briefs, storyboard, acting and timing templates, a fictional worked example, an illustrated selector, visual review worksheets and optional local review tools.


