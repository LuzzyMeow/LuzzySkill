# edit-plan.json 结构与校验

`edit-plan.json` 是 game-roughcut 唯一的“内容真相”。脚本不会改它；渲染、字幕、EDL
都从它派生。请在模型读完转写后手写，不要用脚本自动生成。

## 1 · 顶层字段

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `source` | 是 | string | 源视频绝对路径（Windows 用 `/` 或 `\\\\` 均可，JSON 里正斜杠最稳） |
| `project_name` | 否 | string | 工程/成片文件名前缀，默认取源文件名 |
| `source_duration_s` | 否 | number | 源时长（秒），仅用于 `plan_report` 计算占比 |
| `width` | 否 | int | 输出宽，默认从源探测 |
| `height` | 否 | int | 输出高，默认从源探测 |
| `fps` | 否 | number | 输出帧率，默认从源探测（本机素材为 90） |
| `keep` | 是 | array | 按时间升序的保留段，不能为空 |
| `export` | 否 | object | `bitrate_kbps`（默认 20000）、`audio_bitrate_kbps`（默认 320） |

## 2 · keep[] 每项

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `id` | 否 | string | 唯一 id，默认 `k01`…；建议手写 |
| `start` | 是 | number | 源时间轴起点（秒，浮点） |
| `end` | 是 | number | 源时间轴终点（秒，浮点） |
| `reason` | 否 | string | 一句话说明为什么保留；会写进工程备注/交付报告 |

## 3 · 渲染前校验（render_cut.py 会做）

1. `source` 文件存在。
2. `keep` 非空。
3. 每段 `end > start`。
4. 按数组顺序单调：`start >= 上一段 end`（不允许重叠/倒序）。
5. 每段 `end <= 源时长 + 0.01`。

不满足会直接报错退出，不会产出半成品。

## 4 · 时间单位

- plan 用**秒**（浮点）。
- FilmCraft 内部用 **tick**：`1 s = 254,016,000,000 ticks`。
- `render_cut.py` 调 `common.ticks()` 转换；不要手写 tick 进 plan。

## 5 · 与字幕/工程的关系

- `build_subtitles.py` 把源 `transcript` 的每个词按 keep 区间映射到成片时间轴：
  输出时间 = 该词在源中的时间 - 所在 keep 段的 start + 该段之前的累计时长。
- 落在被删区间内的词不会出现在 SRT。
- `render_cut.py --transcript` 接收 `build_subtitles.py` 生成的 `<name>.transcript.json`，
  在保存工程前通过 `transcript.set` 写入，FilmCraft GUI 里能看到词级转写。

## 6 · 完整示例

```json
{
  "source": "D:/recordings/2026-11-21 20-33-14.mov",
  "project_name": "2026-11-21_roughcut",
  "source_duration_s": 7298.92,
  "width": 1920,
  "height": 1080,
  "fps": 90,
  "keep": [
    {"id": "k01", "start": 12.4, "end": 78.9, "reason": "开场角色创建与第一个任务，保留世界观"},
    {"id": "k02", "start": 305.2, "end": 362.7, "reason": "第一次遇到 Boss，翻车且笑点密集"},
    {"id": "k03", "start": 1200.0, "end": 1298.5, "reason": "关键剧情选择，影响后续分支"},
    {"id": "k04", "start": 5400.8, "end": 5489.2, "reason": "最终 Boss 首杀，全程高能"}
  ],
  "export": {"bitrate_kbps": 20000, "audio_bitrate_kbps": 320}
}
```

## 7 · 自检命令

```powershell
python skills/game-roughcut/scripts/plan_report.py --plan edit-plan.json --source-duration 7298.92
python skills/game-roughcut/scripts/inspect_plan_bounds.py --plan edit-plan.json --transcript work/transcript_speakers.json
```

- `plan_report` 输出 `total_keep_s`、`kept_percent`、`min/max/median_range_s`、`gaps_removed_s`、
  `overlaps_or_out_of_order`（必须 0）。
- `inspect_plan_bounds` 输出每个边界的 `word_before_start/word_after_start/word_before_end/word_after_end`；
  `ranges_with_mid_word_cuts` 必须为 0。若不为 0，按提示把边界挪到词外 0.1–0.3 秒。
