# 来源与许可登记（notice-source）

本文件登记 `luzzy-unity-mcp` 的上游版本、许可义务、本地改动和同类项目核验结果。更新技能或对外分发前先读本表。

## 1. 技能自身

| 项目 | 内容 |
|---|---|
| 技能名 | `luzzy-unity-mcp` |
| 整理日期 | 2026-11-25 |
| 原创内容许可 | MIT（本技能新增的说明、索引与工作流整理文字） |
| 上游代码许可 | MIT，Copyright (c) 2025 CoplayDev |
| 分发注意 | 分发时保留根 `LICENSE`、`vendor/MCPForUnity/LICENSE` 和本文件 |

## 2. 上游资料登记

| 上游名 | 仓库 URL | 跟踪版本 | 快照 commit | 抓取日期 | 许可证 | 许可义务文件 | 本技能中的位置 | 本地相对上游的改动 |
|---|---|---|---|---|---|---|---|---|
| MCP for Unity（CoplayDev） | https://github.com/CoplayDev/unity-mcp | `beta` 分支；本地快照 `10.3.1-beta.7`，上游当日为 `10.3.1-beta.11` | `not a git snapshot`（vendor 目录无 `.git`；内容基线对应短 commit `41f6671`） | 2026-11-03（目录时间）；上游核验 2026-11-25 | MIT，Copyright (c) 2025 CoplayDev | `vendor/MCPForUnity/LICENSE` | `vendor/MCPForUnity/` | vendor 运行时代码无本地补丁；原快照 761 个文件中 759 个仅换行符不同、其余字节一致；另补上游 LICENSE 与技能文档 |
| MCP for Unity 官方文档 | https://coplaydev.github.io/unity-mcp/ | 2026-11-25 页面快照 | `not a git snapshot` | 2026-11-25 | 文档版权归 CoplayDev；仓库代码为 MIT | 无单独文档许可证文件 | `references/05-official-runtime-guide.md` | 仅摘录并改写成操作说明，未整篇复制 |

## 3. 版本核对

| 渠道 | 版本或 commit | 日期 | 依据 |
|---|---|---|---|
| 本地 vendor | `10.3.1-beta.7` | 2026-11-03（目录时间） | `vendor/MCPForUnity/package.json` |
| 上游 stable release | `v10.3.0` / `aa5fc638d623f56178d50329d9ad8c541a57fe66` | 2026-10-04T02:52:24Z | GitHub Releases API |
| 上游 `main` HEAD | `81542a7e86292b5c4c21b1782c5af23b567f45ce`，package `10.3.0` | 2026-10-19T18:38:11Z | GitHub Commits API + raw package.json |
| 上游 `beta` HEAD | `19b66ecef4ac3a9be22a7a62ea21accb975c39e7`，package `10.3.1-beta.11` | 2026-11-17T15:17:42Z | GitHub Commits API + raw package.json |

`10.3.1-beta.7` 的内容基线（短 commit `41f6671`）到上游 `19b66ec` 的 GitHub compare 页面显示 37 个提交、23 个文件，其中包内 5 个文件；变更涉及 Windows Unicode 路径、Console 日志归类、Blender 参数、Prefab 默认目录和超时错误回传。API compare 返回 `extract_failed`，但公开 compare 页面可读；未逐文件审阅全部 diff，标 `PARTIAL`，不要据此推断未列出的行为变化。

## 4. 同类仓库核验（U4）

核验日期：2026-11-25。数据来自 GitHub Search/Repositories API；星数、提交时间会随时间变化。比对依据为各仓库公开描述、工具面、传输方式、许可证与 issue 活动，未对每个候选做源码级逐文件 diff（NOT_RUN）。

| 仓库 | Star | 最近提交 | 最新 Release | Issue 关闭率 | 许可证 | 与现行方案的重叠 | 可迁移内容 | 结论 |
|---|---:|---|---|---|---|---|---|---|
| [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) | 16,165 | 2026-11-17 | v10.3.0（2026-10-04） | 459/515 ≈ 89% | MIT | 50 工具、25 资源、HTTP/stdio、工具组、C# 自定义工具、AI 资源生成 | 现行上游 | KEEP |
| [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) | 4,694 | 2026-11-24 | 1.14.3（2026-11-24） | 379/424 ≈ 89% | Apache-2.0 | MCP 工具、AI Skills、CLI、任意 C# 方法转工具、完整开发/测试循环 | 可借鉴其 C# 方法暴露与 CLI 思路；迁移需重写工具层 | CANDIDATE |
| [CoderGamester/mcp-unity](https://github.com/CoderGamester/mcp-unity) | 2,020 | 2026-10-11 | 1.5.0（2026-09-03） | 83/87 ≈ 95% | MIT | Unity Editor MCP 连接、面向 Cursor/Claude Code/Codex/Windsurf | 连接与客户端适配思路 | CANDIDATE |
| [FunplayAI/funplay-unity-mcp](https://github.com/FunplayAI/funplay-unity-mcp) | 332 | 2026-11-23 | v0.7.8（2026-11） | 16/16 | MIT | 场景、脚本、测试、截图；进程内 HTTP、PlayMode 输入与录屏 | 可借鉴 PlayMode 验证与录屏接口；工具协议不同，迁移需重写 | CANDIDATE |
| [kitwright/unity-mcp](https://github.com/kitwright/unity-mcp) | 42 | 2026-11-23 | v1.0.2（2026-11-01） | 8/9 ≈ 89% | MIT | Unity Editor MCP 工具服务 | 规模较小，暂不构成迁移理由 | CANDIDATE |

结论：现行 CoplayDev 上游仍在第一梯队（工具面、资源数、客户端覆盖、维护活跃度均领先），保持 `KEEP`；不替换 vendor，不把候选仓库的内容混入本技能。

## 5. 更新流程

1. 用 `https://api.github.com/repos/CoplayDev/unity-mcp/releases/latest` 与 `https://api.github.com/repos/CoplayDev/unity-mcp/commits/beta` 核对 stable 与 beta 版本。
2. 下载目标版本的 `MCPForUnity/package.json`，确认 `name`、`version`、`unity` 与依赖。
3. 若升级 vendor：先在 `<temp-dir>` 外做完整备份，再替换；替换后补跑 `references/05-official-runtime-guide.md` 的版本表和本文件第 2、3 节。
4. 若只更新文档：同步 `references/05-official-runtime-guide.md` 的官方事实与本文件抓取日期，不改 vendor。
5. 每次更新在 `notice-source.md` 记录版本、commit、日期、许可证和本地改动；未执行的验证标 `NOT_RUN`。
