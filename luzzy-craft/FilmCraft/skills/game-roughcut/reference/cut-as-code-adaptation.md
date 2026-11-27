# 从 cut-as-code 的本地化改编说明

## 来源

- 仓库：<https://github.com/WhiteTowerAI/cut-as-code>
- 提交：`a96c13e6eaa72e6882e78df08ee4c04fa7be3bc4`（2026-10-07）
- 许可：MIT（Copyright (c) 2026 WhiteTowerAI），全文见 `cut-as-code-LICENSE`。
- 参考的 SKILL：`skills/video-cut/SKILL.md`、`skills/video-understand/SKILL.md`。

## 继承的核心思想

1. **“code is the edit”**：编辑决策写成结构化 JSON（cut-as-code 叫 `edit_coarse.json`，
   本技能叫 `edit-plan.json`），每个 keep/drop 都有 `start/end/reason`，可审计、可重放。
2. **模型决定内容，脚本决定帧**：模型只负责“保留哪段、为什么”；切点精度、tick 换算、
   渲染、自检交给脚本。
3. **边界词安全**：切点必须落在句末/词间静音，绝不切在词中间；cut-as-code 的
   `inspect_bounds.py` 对应本技能的 `inspect_plan_bounds.py`。
4. **自检不可跳过**：渲染后必须探针 + 抽帧 + 音量检查；cut-as-code 还会重转写对稿，
   本技能保留探针/抽帧/音量检查，字幕由 plan 映射生成。
5. **先理解、后剪辑**：cut-as-code 的 `video-understand` 先建立词级转写与客观指标；
   本技能对应“转写 → 音频扫描 → 说话人 → 候选 → 读稿”的证据层。

## 为游戏实况做的改动

| cut-as-code | 本技能 | 原因 |
|---|---|---|
| 对整条时间线做 keep/drop 平铺 | 先从候选窗选段，再写 keep 列表 | 3–5 小时游戏录像大部分是跑图/菜单，平铺全片成本高、易漏高光 |
| 转写 + 静音/语速/填充词分析 | 转写 + 响度/能量/频谱扫描 + 说话人分离 | 游戏高光常由“突然的惊呼/笑声/爆炸声”标记，纯文本不够 |
| ffmpeg 直接裁切拼接 | FilmCraft CLI 生成 `.fcproj/.edl/.mov` | 用户已有 Craft 工具；`.fcproj` 可继续 GUI 精剪 |
| 自动 varispeed（1.0–1.3×） | 不做变速 | 游戏实况的操作节奏是内容的一部分，变速会破坏观感 |
| 下载 YouTube / 项目管理脚手架 | 只处理本地文件，输出目录即项目 | 用户素材是本地 OBS 录像，不需要下载器与多级 review 目录 |
| 英文/通用场景 | 中文游戏解说优先，兼顾 en/ja | 用户主要中文游戏实况；Whisper medium 多语言可用 |

## 没有直接复制的部分

- 没有复制 cut-as-code 的 Python 运行时、UI、下载器、项目协议、`build_edit.py`、
  `assign_speed.py`、`cut_render.py` 等代码；本技能脚本是从零实现的轻量版，
  仅借鉴其工作流与边界原则。
- 没有复制其示例视频、素材、模型。
- 若未来需要更复杂的“全片平铺 + 自动变速 + 重转写对稿”，可参考原仓库对应脚本，
  但应先确认许可与依赖。

## 许可合规

本技能 `game-roughcut` 的脚本以 MIT 发布；再分发时请保留：
- 本说明文件；
- `reference/cut-as-code-LICENSE`；
- FilmCraft 自身的 LICENSE/NOTICE。
