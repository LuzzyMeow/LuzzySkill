---
name: game-roughcut
description: |
  游戏实况长录像（3–5 小时）的本地自动粗剪子技能：本地 faster-whisper 词级转写 +
  音频能量扫描 + 说话人分离 → 生成候选高光窗 → 大模型阅读转写、手写 edit-plan.json →
  FilmCraft 渲染 .fcproj/.edl/.mov → 自动产出 SRT 与纯文本。
  面向“不是直播高光，而是完整游戏实况”的场景：保留剧情推进、战斗、翻车、搞笑对话，
  去掉跑图、加载、菜单、背包整理、重复刷怪、长时间沉默。精剪、字幕样式、调色、音效不做。
  触发词：游戏视频粗剪、游戏实况剪辑、高光、搞笑点、把这场剪一下、剪第一版、粗剪、
  去掉跑图/菜单/加载、3 小时录像剪成精华、game rough cut。
  English triggers: game recording rough cut, gameplay highlight cut, long gameplay edit,
  first cut, remove boring parts, transcribe and cut gameplay, auto rough cut.
license: MIT (glue scripts); adapted from WhiteTowerAI/cut-as-code (MIT)
metadata:
  version: "0.1.0"
  created: "2026-11-24"
  updated: "2026-11-24"
  source_inspiration: "https://github.com/WhiteTowerAI/cut-as-code @ a96c13e (video-cut / video-understand)"
---

# Game Roughcut · 游戏实况自动粗剪

> **模型做编辑决策，脚本做精确执行。** 本技能不是“一键自动剪片黑盒”：脚本只负责
> 转写、量化、切帧和渲染；保留哪一段、为什么保留，由你（大模型）读转写与候选后手写
> `edit-plan.json`。这样每一刀都有理由，且随时可在 FilmCraft 里改。

## 0 · 什么时候用 / 不用

**用：**
- 用户有一整场游戏实况录像（常见 1–5 小时，本技能按 3–5 小时设计），想要第一版可看的粗剪。
- 用户说“把跑图、菜单、加载、无聊的部分剪掉”“挑出搞笑和高光”“剪成 30–60 分钟”。
- 需要同时产出 SRT 字幕和纯文本，供用户后续自己上字幕/精剪。

**不用：**
- 短视频/直播切片（<10 分钟、依赖弹幕热度）——用 `hotclip` 一类工具更合适。
- 需要转场、特效、调色、字幕样式、音效设计——本技能只做 P0 粗剪，交付 `.fcproj` 让用户在
  FilmCraft GUI 里继续。
- 没有音轨的纯游戏画面——没有语音证据，只能按画面/音频能量粗筛，效果差，应先告知用户。

## 1 · 开始前必须问用户（4 个问题）

每次运行前用一次提问确认，不要自作主张：

1. **源文件**：要剪哪个文件？默认列出源目录最近的 `.mov/.mp4` 让用户选；不要猜。
2. **目标成片**：想要多长？给三档参考：
   - “精华版 20–40 分钟”（只留最强高光/搞笑/关键剧情）
   - “标准版 60–90 分钟”（保留主要剧情线，仍删跑图/菜单/重复）
   - “轻剪版 2–3 小时”（只删明显空转，尽量保留过程）
3. **说话人上限**：这局一共几个人说话？（默认 4；单人解说填 1）
4. **输出目录**：默认 `<源文件目录>/<源文件名>_roughcut/`，确认磁盘剩余空间是否足够
   （1 小时成片约 9–12 GB；3 小时源剪 1 小时约 10 GB，另加工程与临时 WAV 约 1–2 GB）。

如果用户没有明确目标时长，按“标准版 60–90 分钟”先做，并在交付时说明可再收紧。

## 2 · 全流程与耗时

```text
源视频
  → [1] 抽 16k 单声道音频           （秒级）
  → [2] faster-whisper 词级转写       （约 0.21× 实时：3h≈37min，5h≈62min）
  → [3] 音频能量扫描                 （约 1–2 分钟/3h）
  → [4] 说话人分离（可选）           （约 0.045× 实时：3h≈8min）
  → [5] 候选窗生成                   （秒级）
  → [6] 模型读转写、手写 edit-plan   （10–40 分钟，取决于素材与目标）
  → [7] SRT/TXT 生成                 （秒级）
  → [8] FilmCraft 渲染 .fcproj/.edl/.mov （约 0.55× 实时：1h 成片≈33min）
  → [9] 自检                         （1–3 分钟）
  → [10] 交付
```

**总耗时参考**：3 小时源剪 1 小时成片，CPU 机器约 1.5–2 小时（不含模型读稿时间）。

## 3 · 目录约定

所有中间产物放在输出目录的 `work/`，交付物放输出目录根：

```text
<out>/
  work/
    audio16k.wav              ← 16 kHz mono
    transcript.json           ← asr-local 原始词级转写
    transcript.srt/.txt
    audio_features.json       ← 音频能量/响度
    diarization.json          ← 说话人段落（可选）
    transcript_speakers.json  ← 带说话人标签的转写（可选）
    candidates.json           ← 候选高光窗
    chunks/                   ← ASR 分块缓存（可删）
  edit-plan.json              ← ★ 手写编辑决策，唯一内容真相
  <name>.fcproj               ← FilmCraft 工程（可继续精剪）
  <name>.edl                  ← 给其他 NLE 的参考
  <name>.mov                  ← 成片（H.264 Main / AAC）
  <name>.srt                  ← 字幕
  <name>.txt                  ← 纯文本副本
  render_report.json
  verify/                     ← 自检报告 + 三帧 PNG
```

`work/` 在用户确认成片前不要删：重剪需要源转写与特征。交付确认后可只保留 `edit-plan.json` 与交付物。

## 4 · 步骤 1：抽音频

在 `FilmCraft/` 根目录执行：

```powershell
python skills/asr-local/scripts/extract_audio.py "<源视频>" "<out>/work/audio16k.wav" --mode mid
```

- `mid` = (L+R)/2，游戏解说通常在中置；左右声道反相的 BGM 会被部分抵消，Whisper 更稳。
- 若人声只在单侧：用 `--mode left` / `right`。
- **不要**直接拿 48 kHz 原始轨做分离/转写；后续脚本都要求 16 kHz mono。

## 5 · 步骤 2：词级转写

```powershell
python skills/asr-local/scripts/transcribe.py --input "<out>/work/audio16k.wav" --out-dir "<out>/work" --language auto
```

- 3–5 小时用**后台任务**跑，记录 job id；脚本每块打印进度。中断后同命令重跑会续跑。
- 已知中文可写 `--language zh`；不确定用 `auto`。游戏开场音乐可能让 auto 误判，若前 90 秒
  转写明显不是中文，重跑时指定 `--language zh`。
- 产出 `work/transcript.json`、`transcript.srt`、`transcript.txt`。
- 如果转写质量差（大量错字/漏句），先检查音频前端；不要急着重型人声分离，参考 §11。

## 6 · 步骤 3+4：音频扫描与说话人分离

```powershell
# 音频能量/响度特征（响度峰值、过零率、频谱质心、flux）
python skills/game-roughcut/scripts/scan_audio.py "<out>/work/audio16k.wav" "<out>/work/audio_features.json"

# 可选：有多个说话人时做分离（先问用户 max-speakers）
python skills/speaker-diarize/scripts/diarize.py "<out>/work/audio16k.wav" "<out>/work/diarization.json" --max-speakers 4 --threshold 0.78

# 把说话人标签合并进 transcript
python skills/speaker-diarize/scripts/assign_speakers.py "<out>/work/transcript.json" "<out>/work/diarization.json" "<out>/work/transcript_speakers.json"
```

- 单人解说：跳过 diarization，后续把 `--transcript work/transcript.json` 传给候选脚本即可。
- 多人但分离结果出现很多 1–2 秒的“幽灵说话人”：把 `--threshold` 提到 0.82–0.85，
  或把 `--max-speakers` 降到实际人数。
- **说话人分离只影响标签，不影响 ASR 时间轴**；两条结果按时间对齐，不会漂移。

## 7 · 步骤 5：生成候选窗

```powershell
python skills/game-roughcut/scripts/build_candidates.py --transcript "<out>/work/transcript_speakers.json" --features "<out>/work/audio_features.json" --out "<out>/work/candidates.json" --max 80
```

- 输出 `candidates[]`，每项含 `id/start/end/duration/score/density/reasons/speakers/excerpt/segment_indices`。
- 打分规则：笑声 +3、惊呼/情绪爆发 +2.5、提问 +1、受击/危险 +1、语速快 +1、音量峰值 +1~3；
  相邻高分窗自动合并，最长 60 秒（`--max-window`）。
- **候选是“召回”，不是“最终选择”**。分数高不代表一定保留：长时间跑图配激昂 BGM 也可能有音量峰值；
  真正好笑的一段可能音量不高。必须读原文判断。

## 8 · 步骤 6：读转写、写 edit-plan.json（核心）

### 8.1 怎么读 3–5 小时转写

不要一次性把整个 `transcript.json` 塞进上下文。按候选窗和章节分批读：

```powershell
# 看候选窗附近的原文（前后各 1 段）
python skills/game-roughcut/scripts/show_transcript.py --transcript "<out>/work/transcript_speakers.json" --from 600 --to 780

# 全文搜关键词（笑声、惊呼、特定游戏事件）
python skills/game-roughcut/scripts/show_transcript.py --transcript "<out>/work/transcript_speakers.json" --grep "笑死" --context 2

# 按 20–30 分钟一段通读，先建立章节地图
python skills/game-roughcut/scripts/show_transcript.py --transcript "<out>/work/transcript_speakers.json" --from 0 --to 1800
```

建议顺序：
1. 先读 `candidates.json` 的 top 30 摘要，建立“哪些时间段有料”的地图。
2. 再按时间顺序通读全文（每次 20–30 分钟），记录：章节开始/结束、比赛/副本、翻车、搞笑对话、剧情节点。
3. 对每个准备保留的候选，用 `--from/--to` 读上下文，确认前后因果完整。
4. 对准备丢弃的候选，看 `excerpt` 是否只是“音量高但内容空”的跑图/战斗噪音。

### 8.2 取舍标准（游戏实况版）

| 保留 | 丢弃 |
|---|---|
| 剧情推进、任务开始/完成、Boss 首次尝试、关键胜利/失败 | 跑图、赶路、加载、菜单、背包整理、设置界面 |
| 翻车/团灭/惊险反杀/极限操作 | 重复刷怪、重复死亡且无新信息、挂机 |
| 多人互动、互相吐槽、搞笑对话、语音聊天名场面 | 长时间沉默、无信息量闲聊、观众弹幕朗读 |
| 用户明确提到的游戏事件（“这个 Boss”“刚才那波”） | 与主线无关的支线且用户未要求保留 |
| 有情绪峰值的反应（惊呼、笑、叹气） | 只有 BGM 没有解说的过场 |

**叙事完整性优先于“短”**：一段 45 秒的 Boss 战，保留 30 秒但切成 3 段 10 秒，观感会很碎；
宁可保留一个完整 30–60 秒段落。相邻候选如果能连成 2–3 分钟的小章节，就合并保留中间内容。

### 8.3 边界规则

- **绝不切在词中间**：start/end 必须落在词与词之间的静音或句末。用
  `inspect_plan_bounds.py` 检查。
- start 提前 0.3–0.8 秒进入画面/语音；end 延后 0.5–1.0 秒，让反应和笑声完整。
- 切掉段前后如果有“哎等等”“刚才那个”之类指代，说明前文不能删；读上下文确认。
- 同一段不要重复使用（plan 必须时间递增、无重叠）。
- 最短保留 3 秒；常见 10–90 秒；单段超过 3 分钟考虑在自然停顿处拆成两段。

### 8.4 edit-plan.json 格式

```json
{
  "source": "D:/recordings/2026-11-21 20-33-14.mov",
  "project_name": "2026-11-21_roughcut",
  "source_duration_s": 7298.92,
  "width": 1920,
  "height": 1080,
  "fps": 90,
  "keep": [
    {"id": "k01", "start": 12.4, "end": 78.9, "reason": "开场捏脸+第一个任务，保留世界观铺垫"},
    {"id": "k02", "start": 305.2, "end": 362.7, "reason": "第一次遇 Boss，翻车但笑点密集"}
  ],
  "export": {"bitrate_kbps": 20000, "audio_bitrate_kbps": 320}
}
```

- `source` 用绝对路径；`project_name` 会成为 `.fcproj/.mov/.srt` 的文件名。
- `width/height/fps` 默认从源自动探测；源是 1920×1080/90fps 时写死可避免误判。
- `export.bitrate_kbps` 按源码率档位：源 20Mbps 用 20000，源 28Mbps 用 28000；不写时 `render_cut.py` 自动取源视频码率最近的 1Mbps 档。音频固定 AAC 320kbps/48kHz。
- `keep` 按时间升序；`reason` 写人话，方便用户回看为什么保留。

详细 schema 见 [`reference/edit-plan.schema.md`](reference/edit-plan.schema.md)。

### 8.5 计划自检

```powershell
python skills/game-roughcut/scripts/plan_report.py --plan "<out>/edit-plan.json"
python skills/game-roughcut/scripts/inspect_plan_bounds.py --plan "<out>/edit-plan.json" --transcript "<out>/work/transcript_speakers.json"
```

- `plan_report` 看总时长/占比/段数/最短最长/重叠；对照 §1 的目标时长迭代删减。
- `inspect_plan_bounds` 看每个边界前后词；`ranges_with_mid_word_cuts` 必须为 0。
- 如果总时长超标 20% 以上：优先删“低密度长段”（跑图+闲聊），不要机械等比例截短每段。

## 9 · 步骤 7：生成 SRT / TXT / FilmCraft 转写

```powershell
python skills/game-roughcut/scripts/build_subtitles.py --transcript "<out>/work/transcript_speakers.json" --plan "<out>/edit-plan.json" --out-dir "<out>" --basename "<name>"
```

- 产出 `<name>.srt`（已映射到成片时间轴，按句断行）、`<name>.txt`（纯文本副本）、
  `<name>.transcript.json`（FilmCraft `transcript.set` 格式，含 speaker 整数索引）。
- 需要字幕里带说话人：加 `--speaker-prefix`，输出 `说话人1：...`。
- 这一步只做“时间轴映射”，不修改文案；错别字/断句由用户后续精修。

## 10 · 步骤 8：渲染

```powershell
python skills/game-roughcut/scripts/render_cut.py --plan "<out>/edit-plan.json" --out-dir "<out>" --basename "<name>" --transcript "<out>/<name>.transcript.json"
```

- 用 FilmCraft CLI 批量执行：newProject → import → newSequence（空序列）→ 逐段 timeline.place →
  transcript.set → save → exportEdl → exportMedia。
- 输出：`<name>.fcproj`（可 GUI 打开精剪）、`<name>.edl`、`<name>.mov`、`render_report.json`。
- 默认拒绝覆盖同名输出；确认要重渲染同一名称时显式加 `--force`。
- 渲染参数：H.264 Main / yuv420p / 源分辨率 / 源 fps（默认 90）/ 目标码率 / AAC 320kbps 48kHz stereo。
- 90fps 1080p 渲染速度约 0.55× 实时（1 小时成片约 33 分钟）；用后台任务跑。
- 若只是先看结构、不急着出片：`--no-export` 只生成工程和 EDL；质量确认后再补渲染。
- 如果 FilmCraft 报 `exportMedia` 失败：先看 `render_report.json` 和 CLI 尾部错误，常见是路径含
  非法字符或磁盘满；不要重复空参数执行。

## 11 · 可选：用本机音频技能增强（不写死路径）

本机若有音频处理 SKILL（名字含 audio/音频），可以显著改善“人声被 BGM/枪声压住”的素材。
**路径必须运行时发现**，不要写死 `luzzy-audio_tool`：

```powershell
python skills/game-roughcut/scripts/find_audio_skill.py
```

脚本会输出候选路径和包含“分轨/人声/分离”的 SKILL.md 行。读到后，按该技能自己的
`SKILL.md` 调用，不要猜测它的命令。

**两级策略：**

| 级别 | 做什么 | 何时用 | 代价 |
|---|---|---|---|
| **L1 语音增强** | 对 `work/audio16k.wav` 做去噪/去混响/人声增强，生成增强轨后重新转写 | 转写错字多、人声被 BGM 淹没 | 3h 约 10–15 分钟 |
| **L2 人声分离** | 只对**候选窗**（合计 20–40 分钟音频）做 vocals 分离，用于说话人分离 | 多人解说且 diarization 假簇严重 | 只跑候选窗，不要全量 3–5h |

- **ASR 用原轨或 L1 增强轨**（Whisper 对 BGM 有鲁棒性）；**diarization 用 L2 分离轨**；
  两条轨时间轴一致，按时间把标签映射回转写。
- L2 不要对 3–5 小时全量跑纯 CPU 分离——可能需要数小时，且粗剪阶段收益有限。
- 若 `find_audio_skill.py` 返回 `found: 0`：跳过本步，直接原轨处理，并在交付中说明。

## 12 · 步骤 9：自检（不可跳过）

```powershell
python skills/game-roughcut/scripts/verify_cut.py --plan "<out>/edit-plan.json" --video "<out>/<name>.mov" --out-dir "<out>/verify"
```

必须检查：

1. `all_ok` 为 true；`duration_delta_s` 在容差内（默认 max(0.12, 2/fps)）。
2. 视频流 H.264 Main、分辨率/fps 与计划一致；音频流存在且非静音。
3. 打开 `verify/check_start.png`、`check_middle.png`、`check_end.png` 三帧，**目视确认是游戏画面**，
   不是黑屏/菜单/错误画面。用图像查看工具，不要只看文件名。
4. 若时长偏差 > 1 秒或画面不对：先修 `edit-plan.json`（不要改导出参数掩盖问题），再重渲染。

另外建议：抽听成片开头/中间/结尾各 10 秒，确认没有吞字、没有突然静音、没有音画不同步。

## 13 · 步骤 10：交付清单

交付至少包含：

- `<name>.mov`：成片（H.264 Main / AAC 48k stereo）。
- `<name>.srt`：成片时间轴字幕。
- `<name>.txt`：纯文本副本。
- `<name>.fcproj`：FilmCraft 工程，用户可继续精剪。
- `<name>.edl`：可选，给其他 NLE。
- 一段简短报告：源时长、成片时长/占比、保留段数、说话人数、ASR 模型与语言、总耗时、
  未做的检查（标注 `NOT_RUN`）、已知限制（如音频分离未使用）。

交付给用户时说明：

> 这是粗剪第一版，保留标准按你选的档位；精剪、字幕样式、转场、调色可以在 FilmCraft
> 打开 `.fcproj` 继续。SRT 已按成片时间轴生成，可直接导入或继续改文案。

## 14 · 失败处理与红线

- **不要删除或移动源文件**：`.fcproj` 只引用源路径。
- **不要覆盖已有输出**：输出目录若已存在同名 `.fcproj/.mov`，先改名或问用户，不要静默覆盖。
- **不要对未知 FilmCraft 命令传空参数**：曾因空参数误建序列；必须显式给参数。
- **不要跳过自检**：导出成功不等于成片正确（曾出现尾部多出全片的问题）。
- **不要用低码率预览代替交付**：用户明确要一份正片 + SRT + TXT，不要额外生成 proxy。
- **不要在 3–5 小时全量上跑重型人声分离**：只对候选窗跑 L2。
- 磁盘不足时先清 `work/chunks/`（ASR 缓存可重建），但保留 `transcript.json` 与 `edit-plan.json`。

## 15 · 参考

- [`reference/edit-plan.schema.md`](reference/edit-plan.schema.md)：plan 字段、校验规则、完整示例。
- [`reference/cut-as-code-adaptation.md`](reference/cut-as-code-adaptation.md)：从 cut-as-code 继承/改写了什么、许可与来源。
- [`reference/game-selection-rubric.md`](reference/game-selection-rubric.md)：游戏实况取舍细则与常见误判。
