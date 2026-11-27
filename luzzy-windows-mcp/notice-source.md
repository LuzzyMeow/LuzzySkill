# 来源与复核记录

复核日期：2026-11-25（Asia/Shanghai）。

## 一手来源

- Windows-MCP：<https://github.com/CursorTouch/Windows-MCP>
- v0.9.0 Release：<https://github.com/CursorTouch/Windows-MCP/releases/tag/v0.9.0>
- v0.9.0 README：<https://github.com/CursorTouch/Windows-MCP/blob/v0.9.0/README.md>
- PyPI `windows-mcp`：<https://pypi.org/project/windows-mcp/>
- Microsoft Learn UIA：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-uiautomationoverview>
- Microsoft Learn UIA 安全：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-securityoverview>
- Microsoft Learn DPI：<https://learn.microsoft.com/zh-cn/windows/win32/hidpi/high-dpi-desktop-application-development-on-windows>
- Microsoft Learn 虚拟屏幕：<https://learn.microsoft.com/zh-cn/windows/win32/gdi/the-virtual-screen>
- Microsoft Learn UIPI 排错：<https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-automate/desktop-flows/ui-automation/uipi-issues>

完整来源和对应事实见 `references/01-official-notes.md`。

## 本机观察

- `wmcp.mjs check`：`serverInfo.name=windows-mcp`、`serverInfo.version=4.1.6`、protocol `2024-11-05`、20 个工具。
- uv 工具元数据：`windows_mcp-0.8.5.dist-info`，包版本 0.8.5。
- `DisplayInventory`：单显示器、2560×1440、96 DPI、scale 1.0。仅作为返回结构例证，不写入操作常量。
- 本机 0.8.5 的 Snapshot 长遍历、WaitFor 前台条件为空、Scrape DOM 缺失是环境观察，不外推为官方通病。

## 本地改动清单

- 目录与 frontmatter 更名为 `luzzy-windows-mcp`，同步 README、评估用例和跨技能脚本路径。
- 重写主文档与五个 references：补齐版本口径、0.9.0 增量、坐标原点、UAC/UIPI、远程认证、数据最小化和排错边界。
- 修复历史损坏的 Markdown 回引号，统一 references 的 `NN-slug` 命名。
- 加固 `uia.ps1`：DPI 感知、重名拒绝、禁用/离屏检查、密码字段跳过、焦点复核、目标窗口矩形包含检查和点击前二次确认。
- 保留上游包名 `windows-mcp` 和既有脚本命令接口，避免把技能名误写进可执行文件名。

## 冲突与口径

- 本机 0.8.5 的参数以 `tools/list` 实测 schema 为准；0.9.0 能力只引用官方 README、release notes 和 tag 源码。
- Windows 平台约束以 Microsoft Learn 为准；本机环境观察只作带日期的案例，不覆盖官方行为。
- 官方 0.9.0 与本机 0.8.5 冲突时按版本分列，不混写成同一版本的参数。

## 本次验证（2026-11-25）

- `check_portability.py`：0 error；保留 3 个既有脚本文件名的 snake_case warning，未改动公开命令接口。
- `wmcp.mjs`：Node 语法通过；`check` 握手成功，返回 20 个工具；缺少 ToolName 时返回退出码 1。
- `uia.ps1`、`crop.ps1`：保存为 UTF-8 BOM；Windows PowerShell 5.1 `Parser.ParseFile` 通过，PowerShell 5.1 只读 `find` 返回 1 个元素、`dump` 返回 82 个元素；PowerShell 7 只读 `dump` 返回 82 个元素。
- `evals.json`：JSON 解析通过，`skill_name=luzzy-windows-mcp`，12 个行为用例。
- 旧目录与旧脚本路径引用：全库检索无残留；上游包名 `windows-mcp` 按原样保留。

## 未执行

- Windows-MCP 0.9.0 安装和端到端 GUI 操作：**NOT_RUN**。
- 真实点击、输入、窗口恢复和焦点抢占：**NOT_RUN**，避免干扰用户当前桌面。
- UAC、锁屏、RDP 和混合 DPI 副屏场景：未做破坏性或权限变更实测；依据微软官方约束记录。
