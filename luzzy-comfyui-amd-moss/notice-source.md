# 外部来源与许可标注

> 本文件集中登记 `luzzy-comfyui-amd-moss` 收录的外部来源、版本、许可证与改动边界。
> 本技能是**知识库与操作手册**，不复制上游源码或正文；以下登记用于追溯与升级核对。

## 1. 当前收录清单

字段与 `luzzy-distill-skill` 的 `references/16-update-and-portability-playbook.md` §1.2 九字段对应。

| 上游 | 仓库 URL | 跟踪版本 | 快照 commit | 抓取日期 | 许可证 | 许可义务文件 | 本技能中的位置 | 本地改动 |
|---|---|---|---|---|---|---|---|---|
| ComfyUI 核心 | <https://github.com/comfyanonymous/ComfyUI> | 本机 v0.44.0；官方文档复核到 v0.46.2 | not a git snapshot | 2026-11-25 | GPL-3.0 | `LICENSE` | `references/07`、`references/11`、`references/14` | 只做事实归纳与命令改写，未复制源码 |
| ComfyUI 官方文档 | <https://docs.comfy.org> | 2026-11 当前文档 | not a git snapshot | 2026-11-25 | 文档版权归 Comfy Org；未发现可再分发许可声明 | 无（仅链接引用） | `references/07`、`references/08`、`references/11` | 摘要、翻译与本地实测校正 |
| OpenMOSS/MOSS-Image | <https://github.com/OpenMOSS/MOSS-Image> | 原生 ComfyUI 支持合并于 2026-10-16（commit `e087d8f6`） | not a git snapshot | 2026-11-25 | Apache-2.0 | `LICENSE` | `references/08`、`references/13` | 摘要与本地实测校正；未复制仓库文件 |
| Comfy-Org/MOSS-Image 权重 | <https://huggingface.co/Comfy-Org/MOSS-Image> | 模型仓库 main（文件清单按 2026-11） | not a git snapshot | 2026-11-25 | Apache-2.0（MOSS-Image 模型卡声明） | 模型卡与上游 `LICENSE` | `references/08`、`references/03` | 只记录文件名、大小、目录与参数，不包含权重 |
| Comfy-Org/MoGe | <https://huggingface.co/Comfy-Org/MoGe>、<https://github.com/microsoft/MoGe> | `moge_3_vitg_fp16.safetensors`（2.50GB） | not a git snapshot | 2026-11-25 | NOASSERTION（GitHub 未识别；使用前以模型卡为准） | 模型卡 | `references/08`、`references/03` | 只记录依赖关系与文件名 |
| AMD ROCm 文档 | <https://rocm.docs.amd.com> | ROCm 10.2.0（兼容矩阵页面日期 2026-08-26） | not a git snapshot | 2026-11-25 | AMD 文档条款；未发现可再分发许可声明 | 无（仅链接引用） | `references/09`、`references/07`、`references/05` | 摘要与版本边界说明 |
| ComfyUI-Manager | <https://github.com/Comfy-Org/ComfyUI-Manager> | main（2026-11-24 更新） | not a git snapshot | 2026-11-25 | GPL-3.0 | `LICENSE` | `references/10` | 只记录安装方式 |
| ComfyUI_Comfyroll_CustomNodes | <https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes> | 2024-07-24 最后更新 | not a git snapshot | 2026-11-25 | NOASSERTION（仓库未提供可识别 LICENSE） | 无 | `references/10` | 只记录节点用途 |
| ComfyUI-KJNodes | <https://github.com/kijai/ComfyUI-KJNodes> | main（2026-11-23 更新） | not a git snapshot | 2026-11-25 | GPL-3.0 | `LICENSE` | `references/10` | 只记录节点用途 |
| rgthree-comfy | <https://github.com/rgthree/rgthree-comfy> | main（2026-10-30 更新） | not a git snapshot | 2026-11-25 | MIT | `LICENSE` | `references/10` | 只记录节点用途 |
| ComfyUI_LC123_nodes | <https://github.com/lonecatone23/ComfyUI_LC123_nodes> | v1.55.4（本机） | not a git snapshot | 2026-11-25 | MIT | `LICENSE` | `references/10`、`references/02` | 记录私有节点缺失与替代方案 |
| ComfyUI-INT8-Fast-ROCM | <https://github.com/patientx/ComfyUI-INT8-Fast-ROCM> | main（2026-10-17 更新） | not a git snapshot | 2026-11-25 | AGPL-3.0 | `LICENSE` | `references/10` | 只记录可选性与本机禁用原因 |

## 2. 我们对上游做了什么

| 动作 | 对象 | 说明 |
|---|---|---|
| 摘要 | 官方文档、README、模型卡 | 转写为中文操作手册；保留关键参数、版本、错误文本与链接 |
| 本地校正 | ComfyUI 0.44 + RX 6800 XT 实测 | 记录 bf16 可用、int8 扩散不可用、ROCm 7.2.1 崩溃等本机事实；与官方通用说明分开标注 |
| 新增 | `SKILL.md`、`README.md`、本文件、`references/00–14`、`scripts/` | 均为本技能原创编排与整理，不是上游原文 |
| 未做 | 上游源码、权重、模板 JSON | 未复制、未打包、未再分发 |

## 3. 许可与使用限制

- **ComfyUI** 为 GPL-3.0；本技能只引用其行为与参数，不包含其代码。若把本技能与 ComfyUI 一起再分发，ComfyUI 本身的许可证仍适用。
- **MOSS-Image** 模型与代码为 Apache-2.0；引用其模型名、参数与论文结论时保留来源链接与版权声明。
- **Comfyroll** 仓库没有可识别的 LICENSE 文件（GitHub 显示 NOASSERTION）；本技能只描述节点名，不复制其代码。
- **ComfyUI-INT8-Fast-ROCM** 为 AGPL-3.0；本技能只说明它在本机因缺 triton 被禁用，不包含其代码。
- **AMD ROCm / ComfyUI 文档** 的版权归各自作者；本技能只做链接引用与摘要，不再分发原文。
- **MoGe** 仓库 GitHub 显示 NOASSERTION；使用其权重前应以模型卡与仓库声明为准。

## 4. 升级检查清单

下次更新时逐项复核：

1. ComfyUI 最新 release 与 `--help` 参数（重点 `--medvram`、`--vram-headroom`、`--lowvram`、缓存参数）。
2. ROCm 最新稳定版与 Windows 验证版本；gfx1030 是否仍只通过 TheRock 多架构 wheel 支持。
3. MOSS-Image 官方教程的模板、模型文件名、最低 ComfyUI 版本。
4. Comfy-Org/MOSS-Image 与 Comfy-Org/MoGe 的文件清单和许可证。
5. 自定义节点仓库的 LICENSE 与节点名变更。
6. 本机实测结论是否仍成立；不成立时更新 `references/06-deployment-record.md` 并在本文件记录差异。
