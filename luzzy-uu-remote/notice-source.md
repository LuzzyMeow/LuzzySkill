# 来源与许可登记（notice-source）

本文件登记 luzzy-uu-remote 的原创内容、引用的官方资料及许可边界。更新技能或分发前先读本表。

## 1. 技能自身

| 项目 | 内容 |
|---|---|
| 技能名 | luzzy-uu-remote |
| 版本 | 1.0.0 |
| 首次整合日期 | 2026-11-24 |
| 原创内容许可 | MIT（技能作者原创的 SKILL.md、scripts、references 文本） |
| 官方资料许可 | 版权归网易（NetEase）所有；本技能仅作离线存档与引用，不改变其许可，也不对其再许可 |
| 分发注意 | 分发时保留本文件与 references/upstream/ 的完整原文；不要删除版权说明 |

## 2. 上游资料登记

| 上游名 | 仓库 URL | 跟踪版本 | 快照 commit | 抓取日期 | 许可证 | 许可义务文件 | 本技能中的位置 | 本地相对上游的改动 |
|---|---|---|---|---|---|---|---|---|
| UU远程 CLI 帮助页 | https://uuyc.163.com/help/cli.html | 页面日期 2026-06-05 | not a git snapshot | 2026-11-24 | 网易版权所有（页面未声明 SPDX） | 无（仅引用） | references/upstream/cli-help-page.md | 转为 Markdown 存档，未改正文 |
| UU远程终端帮助页 | https://uuyc.163.com/help/20260509/40220_1299599.html | 页面日期 2025-01-18 | not a git snapshot | 2026-11-24 | 网易版权所有（页面未声明 SPDX） | 无（仅引用） | references/upstream/terminal-help-page.md | 转为 Markdown 存档，未改正文 |
| UU远程终端博客（2026-05-19） | https://uuyc.163.com/blog/20260519-zd.html | 页面日期 2026-05-19 | not a git snapshot | 2026-11-24 | 网易版权所有（页面未声明 SPDX） | 无（仅引用） | references/upstream/terminal-blog-2026-05-19.md | 转为 Markdown 存档，未改正文 |
| UU远程 CLI 博客（旧版语法） | https://uuyc.163.com/blog/20260625-cli.html | 页面日期 2026-06-25 | not a git snapshot | 2026-11-24 | 网易版权所有（页面未声明 SPDX） | 无（仅引用） | references/upstream/cli-blog-2026-06-25-legacy.md | 转为 Markdown 存档，未改正文 |

## 3. 非上游的第一手依据

| 依据 | 版本/日期 | 位置 | 说明 |
|---|---|---|---|
| 本机 uuyc-cli --help 与运行结果 | 4.48.3.5946 / 2026-11-24 | references/06-verification.md | 当前版本的直接证据；不随技能分发 CLI 本体 |

## 4. 收录边界

- 只收录与 UU远程 CLI 和终端功能直接相关的官方页面；未收录无关的营销页、下载页和客户端安装包。
- 官方页面中的图片只保留原始链接，不下载图片文件。
- 2026-06-25 的旧版 CLI 博客仅作为历史对照存档，正文明确标注“勿按本文操作”。
- 不收录任何账号、设备 ID、密码、验证码或真实个人路径；技能中的设备 ID 与主机名仅为验证记录，分发前可按需脱敏。

## 5. 更新流程

1. 用官方页面核对当前 CLI 版本与命令表；页面日期变化时更新第 2 节。
2. 重新抓取原文到 references/upstream/，保留原文件名与抓取日期。
3. 对照 references/05-sources.md 的冲突表，确认是否新增或消除冲突。
4. 运行 python scripts/check_portability.py 检查本技能目录（此脚本来自 luzzy-distill_skill，不在本技能内）。
5. 在 references/06-verification.md 记录新的实测结果与 NOT_RUN。
