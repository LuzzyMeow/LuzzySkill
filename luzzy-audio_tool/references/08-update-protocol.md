# 08 · 更新机制（上游更新 + 替代品搜索）

> 本技能的知识、模型、CLI 大量来自上游 GitHub 仓库。上游会停更、归档、被更强的项目取代，
> 所以「更新」不是只把旧仓库拉新版本，而是**两件事同时做**。

## 0 触发词

用户说下面任意一句，就走本协议，不要只做其中一半：

- 「检查上游更新」「看看有没有新版本」「更新一下」
- 「有没有更好的方案」「找找替代品」「这个工具还值不值得用」

## 1 两条并行任务（缺一不可）

| 任务 | 目的 | 产出 |
|---|---|---|
| **A 上游同步** | 已收录仓库是否出了新版本、是否归档停更 | 版本/commit 变化表 + 是否仍维护 |
| **B 替代搜索** | 有没有 star 更高、质量更好、同等功能的开源仓库 | 候选对比表 + 换/不换结论与代价 |

**A 与 B 必须并行做。** 只查 A 会漏掉「上游已死但没人告诉你」；只查 B 会漏掉「手上这份要不要先打补丁」。

## 2 执行步骤

### 2.1 A：上游同步

1. 读 `notice-source.md` 登记表，拿到每个仓库的 owner/repo、许可、收录 SHA-256。
2. 逐个查真实状态：

```
https://api.github.com/repos/<owner>/<repo>
  -> stargazers_count / pushed_at / archived / license.spdx_id
https://api.github.com/repos/<owner>/<repo>/commits?per_page=1
  -> 真实末次提交日期
```

3. 对照登记表，输出三列：**旧记录 / 现在 / 判定**（`NEW` / `SAME` / `ARCHIVED` / `UNREACHABLE`）。
4. 若 `archived=true` 或末次提交超过 18 个月 → 在 B 中必须给出替代方案，不能只报「没更新」。

> `archived=true` 的仓库仍可下载使用，但不会有修复与适配，属于**必须迁移**的风险项。

### 2.2 B：替代品搜索

1. 按**功能域**搜索，不要按名字搜（见第 4 节对照表）。
2. 每个候选必须实测下列字段，**拿不到就写 `UNVERIFIED`，不许估算**：

| 字段 | 怎么拿 |
|---|---|
| stars | `api.github.com/repos/<r>` 的 `stargazers_count` |
| 最近活跃 | `pushed_at` + `commits?per_page=1` |
| 许可 | `license.spdx_id`；`NOASSERTION` 时还要看根目录 `LICENSE*` 文件 |
| 输入域 | README 里的采样率 / 单声道 / 音乐 vs 语音 |
| 能否离线 | 是否只需本地权重；有无云端 API 依赖 |
| GPU 需求 | CPU 可否、显存量级 |
| 是否归档 | `archived` |

3. 判定只允许四种：

| 结论 | 含义 |
|---|---|
| `替换` | 功能等价或更强 + 更活跃 + 许可可接受 |
| `补充` | 补上现有工具不做的事（串联使用） |
| `观望` | 有潜力但证据不足（无官方仓库 / 停更 / 许可不明） |
| `不换` | star 高但功能域不符、已停更、或不可离线 |

4. **star 高不等于该换**：UVR（27k★）是 GUI，无法 CLI 化；coqui TTS（46k★）已停更。
   必须同时满足：功能域对、可离线、活跃、许可能用。

### 2.3 汇报格式（固定）

```markdown
## A 上游状态
| 仓库 | 旧记录 | 现在 | 判定 |

## B 替代候选
| 仓库 | stars | 最近提交 | 许可 | 域 | 离线 | 结论 | 一句理由 | 证据 URL |

## 建议
- 要换的（含迁移代价）
- 要补的（含串联方式）
- 明确不换的（含原因）

## 未验证
- 列出所有 UNVERIFIED 与原因
```

## 3 版本对齐铁律

1. **先备份再改**：在技能树之外建快照 zip，改完用 SHA-256 比对。
2. **vendor 原文逐字不动**：要改行为只改 `scripts/`。
3. **改完必须跑**：`scripts/env_check.bat`（模型侧）+ `python scripts/audio/audio_cli.py env`（CLI 侧）。
4. **更新 `notice-source.md`**：字节数、SHA-256、取用日期、版本/commit 全部重写。
5. **未跑的一律 `NOT_RUN`**：不写「应该兼容」。

## 4 功能域对照表（搜索时按这个找）

| 功能域 | 本技能现状 | 已知候选（实测于 2026-11-16） |
|---|---|---|
| 人声带宽扩展 / 修复（48 kHz） | Smule Renaissance Small（46★，MIT，2025-10） | 无人声域同量级替代；AudioSR 1997★ 属通用音乐域、改写更大 |
| 语音降噪 / 去混响 | `audio_cli.py denoise`（ffmpeg 滤镜） | **DeepFilterNet 5028★ MIT+Apache，2026-11 活跃，CPU 实时** ← 首选补充 |
| 音频超分（16k→48k） | 不支持 | FlashSR 226★ / NovaSR 783★ / AP-BWE 206★（输入域 16k，与本机 44.1/48k 素材不符） |
| 分轨（人声/伴奏） | 不支持 | demucs 10411★ **已归档 2024-04** → 改 `python-audio-separator` 1492★ MIT 2026-10 |
| 转写 ASR | `transcribe` 恒 NOT_RUN | `faster-whisper` 26778★ MIT 2026-11；`whisper.cpp` 55225★ |
| TTS | `tts` 恒 NOT_RUN | `piper1-gpl` 6304★ GPL 2026-11；`kokoro` 10139★ Apache；coqui 46230★ **停更 2024-02** |
| 响度测量 | `audio_cli.py loudness`（自研 BS.1770-4） | `pyloudnorm` 793★ MIT（可作交叉校准参考，非替代） |
| 母带 | 不做 | `matchering` 2715★ GPL-3.0；`pedalboard` 6484★ GPL-3.0 |
| 混音知识 | `mixing/` 14 篇 | 上游多为个人仓（star ≤ 3）；清单类 `awesome-music-production` 1561★ |
| 乐理 | music21 2625★ BSD-3 + OpenMusicTheory 398★ | `tonal` 4277★（无 LICENSE）、`study-music` 2348★（无 LICENSE）——只宜链接索引 |
| 插件手册 | Waves 253 / FabFilter 29 / iZotope 485 文件 | 厂商闭源文档，无开源替代 |

## 5 已知风险项（2026-11-16 实测）

| 项 | 事实 | 处理建议 |
|---|---|---|
| demucs 已归档 | `archived=true`，末次提交 2024-04-24 | 将来要做分轨，直接用 `python-audio-separator` |
| coqui TTS 停更 | 末次提交 2024-02-10 | 不作 TTS 后端 |
| 上游音乐知识仓普遍 0–3★ | 10 个归档里 8 个 star ≤ 3 | 当「个人工作流参考」，不当权威 |
| DeepFilterNet 许可字段异常 | API 报 `NOASSERTION`，实为 MIT + Apache-2.0 双许可 | 使用时保留两份 LICENSE |
| OpenMusicTheory 2 年未推 | 398★，末次 2024-07 | 教材内容稳定可用，但不会有新章节 |

## 6 与 `luzzy-distill_skill` 的关系

需要「把上游资料变成结构化知识」或「合并/拆分技能」时，按 `luzzy-distill_skill` 的 Mode A/C/G 执行。
本文件只定义**更新与替代品评估口径**，不重复蒸馏方法论。
