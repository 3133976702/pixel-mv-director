# pixel-mv-director · v1.3

## English

A directing workflow for pixel-art lyric videos. Use it to turn a song into a written director’s cut, test risky shots, and review revisions. You choose the production tools. The package includes no renderer, music, or generation credits.

### Universal edition

This edition is designed for use across projects.

- The workflow and templates are in English. This overview is bilingual.
- No specific agent or renderer is required.
- Bracketed placeholders let you supply your own inputs.
- A fictional worked example illustrates the decisions.

### Start a new visual project

**Choose first. Approve the stills second.** The agent opens with a numbered menu for Arcade Pixel, Oriental HD-2D, Cinematic HD-2D, Hybrid Pixel, Japanese Fighter Pixel or Custom Mix. Reply with a number and any changes to format, light, acting or type. For a visual comparison, open [the offline selector](references/style-picker.html) or [the comparison image](references/style-board.png). Copy your selection back to the chat. No project data is uploaded by the selector.

Try **5** for compact hand-drawn sprites with strong silhouettes and expressive hands. Reply **5 + 2 + 3** for those characters in a layered East Asian setting with cinematic lighting. The optional character study grid stays out of the finished scene.

After the choice, the agent makes four project-specific stills by default. Review A the lead, B the setting, C the interaction and D a second mood with type. Ask for changes by letter. Approve the displayed revision to start the full cut. Autonomous and Economy keep these two user decisions. Image creation needs a capable host or your own tools. A plan-only or critique request can proceed on its own terms.

### Files

- `SKILL.md` — Six-step workflow, production rules, review gates, and acceptance criteria.
- `references/storyboard-template.md` — Project settings, shot table, shot cards, cue log, continuity locks, and four validation groups.
- `references/prompt-templates.md` — Full-production, storyboard/review, and batched-revision briefs.
- `references/character-frame-template.md` — Character master, individual drawings, holds, grip and gait checks, with a flower pickup example.
- `references/timeline-template.md` — Master shot schedule, event placement, JavaScript frame lookup and optional Remotion JSX.
- `references/example-case.md` — Fictional night-train example with an eight-shot plan, sample shot cards, and a timing calculation.
- `references/quality-checks.md` and `references/qc-example.json` — Optional local checks, a synthetic test and a manual alternative.
- `references/art-direction.md` and `references/scene-template.md` — Style options, opening sample review, environment design, three art checks and camera planning.
- `references/qc-observations.json` and `references/camera-example.json` — Synthetic evidence format and a sample camera plan.
- `scripts/` — Four metadata checks, combined runner, video landmark measurements, contact sheets and a four-image review board.
- `LISTING.md` — Marketplace scope, requirements, FAQ, and pricing copy.
- `README.md` — This bilingual overview.

### Quick start

If your agent supports local skills, place the `pixel-mv-director` folder in its documented skill directory. Keep `SKILL.md`, `references/` and `scripts/` together. Otherwise, provide `SKILL.md` and the relevant templates as text. All paths below are relative to the folder containing `SKILL.md`.

For a shot list, open `references/storyboard-template.md`. For a brief, choose A (production), B (planning or review), or C (batch revisions) in `references/prompt-templates.md`. The example is optional.

Start a provisional plan with a concept, duration, lyrics if available, and output format. For review, supply the material to inspect. For production, add authorized audio, timing, assets, and a rendering route. Follow the six steps as applicable.

1. **Assemble and analyze the inputs:** Confirm rights and format. Inspect available audio, lyric timing, and reference evidence, then record any access limits.
2. **Build and approve the director’s cut:** Lock story beats, every shot’s purpose and camera, continuity, color, UI quotas, sound cues, lyric placement, and transitions.
3. **Validate four risk groups:** Test motif payoff, absence/presence or an equivalent matched risk, a prop-contact or transfer risk, and accessory/ending continuity. These are plans until actually rendered and checked.
4. **Render and self-review:** After validation, render a review pass, extract frames, inspect motion, and log observed defects by shot and timecode.
5. **Revise in batches:** Fix shared defect classes together while preserving approved story and timing; provide matched before/after evidence for changed shots.
6. **Complete QC and deliver:** Sweep the full film. Provide the requested, supported deliverables and note unresolved issues, attribution, and any unavailable items.

### Choose the review policy

After you approve the visual samples, use **Interactive** to approve each checkpoint. With **Autonomous** you can explicitly delegate routine creative review. The agent records evidence for the cut, V1–V4 and revisions. Add **Economy** to either for small motion previews and selective rebuilds. Specify any budget limit. None of these settings grants permission to spend, publish or send files.

> Start by showing me the visual options. After I choose, show me the project stills and wait for approval. Direct this pixel MV through delivery. I delegate creative review of the cut, validation groups and revision batches. Use Economy, preserve the approved master format, and report unresolved checks. Keep the work local.

### Optional checks

Run `python scripts/check_all.py references/qc-example.json --observations references/qc-observations.json` from the skill folder with Python 3.9+. The four metadata tools use the standard library. Additional optional tools use Pillow 9.1+ to assemble a sample board, Pillow and FFmpeg 5.1+ for contact sheets, or NumPy 1.20+ with FFmpeg and FFprobe for video landmark measurements. See `references/quality-checks.md` for manual checks and reporting limits.

### Character motion and timing

For example, ask the agent to plan a flower pickup at 24 fps, identify the frame when the stem leaves the ledge and check the grip on either side of that frame. The two templates share action and event IDs. The worked example also maps Shot 7 to individual drawings and sound cues.

Both templates work as text. Use your own approved art and production tools for actual frames. The JavaScript and JSX examples are optional. Remotion users need a compatible project and their own drawing, overlay and soundtrack components. No additional skill is required.

### Rights

You are responsible for rights to audio, lyrics, fonts, references, and production assets. Study references for technique only. Identify AI-generated contributions accurately and follow applicable disclosure rules. This package supplies no music, rendering engine, stock assets, or generation credits.

---

## 中文

`pixel-mv-director` 是一套以导演决策为先的像素风歌词音乐视频工作流。它帮助 AI 智能体分析输入、完成导演剪辑表、验证高风险镜头、管理分批修改，并通过你选择的渲染路线整理交付。它不是渲染器，也不包含音乐或生成额度。

### 通用版特点

- 使用英文编写，并附中英双语说明。
- 不绑定品牌、智能体或渲染器。
- 使用方括号占位符，不依赖私有路径或素材。
- 使用完全虚构的案例，而非真实歌曲或真实制作记录。

### 开工前先选画风，再审样图

智能体会先列出 **1 街机像素、2 东方 HD-2D、3 电影感 HD-2D、4 混合像素、5 日式格斗像素、6 自定义混搭**，等你选择。可以直接回复编号，也能指定画幅、色调、人物表演、歌词和界面。打开[离线选择页](references/style-picker.html#zh)或[六张画风示意图](references/style-board.png)即可看图比较。选择页只生成回复文字，请复制到对话里。

想要发束分明、手势清晰、屈膝有重心的小比例逐帧人物，直接选 **5**。回复 **5 + 2 + 3** 就是日式格斗像素人物、东方层次场景和电影感光影。格纸仅用于人物试镜，正片可以拍安静的告别，也可以拍强动作。

选好后，智能体默认会按本次项目制作 A 主角、B 空场景、C 互动、D 氛围与排版四张样图。可以按字母点改。你明确认可当前整组样图后，才开始完整分镜和后续制作。自主和省额度模式也保留这两次确认。制作样图需要能生成或渲染画面的工具。如果只需要文字策划、现有素材审片或不改画风的小修，可以直接进行。

### 文件

- `SKILL.md`：六步工作流、制作规则、审核节点与验收标准。
- `references/storyboard-template.md`：项目规格、镜头表、镜头卡、同步记录、连续性要求和四组验证清单。
- `references/prompt-templates.md`：完整制作、仅分镜／评审、分批修改三类提示词。
- `references/character-frame-template.md` 提供角色母版、逐帧动作表、握持和步态检查，附拿花示例。
- `references/timeline-template.md` 提供全片帧表、事件定位、JavaScript 帧查询和可选的 Remotion JSX 接线示例。
- `references/example-case.md`：虚构夜车案例，演示各决策如何组合。
- `references/quality-checks.md` 和 `references/qc-example.json` 提供检查说明、模拟数据和手动替代流程。
- `references/art-direction.md` 与 `references/scene-template.md` 包含画风选择、样图审核、场景设计和三项美术检查。
- `references/qc-observations.json` 与 `references/camera-example.json` 提供独立观察记录和运镜计划示例。
- `scripts/` 包含四种数据检查、统一运行入口、成片地标比对、抽帧和四张样图拼版工具。
- `LISTING.md`：市场页范围、需求、常见问题与定价文案。
- `README.md`：本双语概览。

### 快速开始

若智能体支持本地技能，按其安装说明放置 `pixel-mv-director` 文件夹，保持 `SKILL.md`、`references/` 和 `scripts/` 同级。也可直接提供技能正文和所需模板。分镜表使用 `references/storyboard-template.md`，完整制作、分镜或审片、批量修改分别选用 `references/prompt-templates.md` 的 A、B、C。示例可按需阅读。

拟稿可先提供概念、时长、已有歌词和输出规格。审片需提供可检查的素材，制作需补齐已授权的音频、时间信息、素材和渲染路线。按任务需要执行以下步骤。

1. **整理并分析输入：**确认授权与格式；检查可用音频、歌词时间和参考证据，并记录工具访问限制。
2. **制定并审批导演剪辑表：**锁定故事节拍、每镜目的与机位、连续性、色彩、UI 配额、声音点、歌词位置和转场。
3. **验证四组风险：**测试母题回收、留白／人物出现或替代匹配风险、道具接触／传递风险，以及配件与结尾连续性。实际渲染并检查前，这些只能算计划。
4. **渲染并自审：**验证通过后渲染审片版，抽帧、看动作并按镜号和时间记录已观察到的问题。
5. **批量修改：**合并同类问题，保留已批准的故事和时间；为实际修改的镜头提供同时间、同景框的前后证据。
6. **终审和交付：**排查全片，只交付本次请求且渲染路线支持的内容，并注明未解决问题、制作归属和无法提供的项目。

### 选择审核方式

样图通过后，默认使用 **Interactive**，由你确认导演稿、四组验证镜和需要整片重渲前的修改。明确授权后可用 **Autonomous**，让智能体按同一标准自审并记录依据。两者都能叠加 **Economy**，先做小范围动态预演，再针对受影响的图层和镜头修改。可写明额度上限。以上选项都不会自动授权付费、发布或外发文件。

> 先让我选画风，再做四张本次项目的样图，等我明确确认后再开工。请全程导演这支像素 MV，导演稿、四组验证镜和常规修订由你自审。启用 Economy，保留约定的成片规格，记录未通过和未验证的项目。只在本地完成。

### 可选检查

在技能目录中用 Python 3.9 或更新版本运行 `python scripts/check_all.py references/qc-example.json --observations references/qc-observations.json`，即可试跑模拟数据。四项数据检查只依赖标准库。样图拼版需要 Pillow 9.1+，抽帧需要 Pillow 和 FFmpeg 5.1+，从视频测量地标位移需要 NumPy 1.20+、FFmpeg 和 FFprobe。手动流程和验收边界见 `references/quality-checks.md`。

### 人物逐帧与时间轴

例如，让智能体按 24 fps 拆解拿花动作，标出花茎离开窗台的准确帧，并检查前后两帧的握持关系。两张模板用相同的动作编号和事件编号连接。虚构案例也把第 7 镜拆成了逐帧动作与声音点。

两张表均可独立使用，无需另装其他技能。制作实际画面需要自备已授权的美术素材及制作工具。代码示例可选，使用 Remotion 时需接入兼容的项目和自己的绘制、叠层及音频组件。

### 权利说明

音频、歌词、字体、参考图和制作素材的使用权限由你负责。参考资料仅用于分析技法。如实说明 AI 生成的部分，并遵守适用的标注要求。本包不提供音乐、渲染引擎、素材库或生成额度。

## v1.3 — Style-first workflow

Pick from six looks (Arcade Pixel, Oriental HD-2D, Cinematic HD-2D, Hybrid Pixel, Japanese Fighter Pixel, Custom Mix) with a visual style board and bilingual style picker, then approve four sample frames (character design, scenery, character-in-scene, lighting and lyric layout) before full production. Upgraded character art (4-5 head proportions, hair, eyes, fingers, grip poses, weight and foot contact), layered scenery with six-plane parallax, camera movement checks measured from real video, and three art acceptance tests. New tools: style picker, sample board generator, camera check and an all-in-one QC runner.
