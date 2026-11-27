# luzzy-windows-mcp：让 Agent 操作 Windows 桌面

本技能固化 Windows-MCP 的用法、版本边界、安全约束和实战配方，供 Agent 在没有命令行、只有 GUI 的软件上代替用户操作桌面：打开/切换窗口、点击、输入、快捷键、读取控件文字、截图看图、读写文件与注册表。

- 上游：<https://github.com/CursorTouch/Windows-MCP>（MIT）
- PyPI 包：`windows-mcp`，<https://pypi.org/project/windows-mcp/>
- 官方最新：0.9.0，2026-11-22 发布；Windows 10/11，Python 3.14+
- 本机基线：Windows-MCP 0.8.5，20 个工具；`wmcp check` 显示的 `serverInfo.version: 4.1.6` 是 FastMCP 框架版本，不是 Windows-MCP 包版本
- 复核日期：2026-11-25

## 前置条件

| 依赖 | 必需 | 说明 |
| --- | --- | --- |
| 操作系统 | Windows 10/11 | 需要已登录、未锁定的交互式桌面会话 |
| Windows-MCP | 0.8.5+（官方最新 0.9.0） | PyPI 包名 `windows-mcp`；0.9.0 要求 Python 3.14+ |
| Python | 安装/升级时需要（0.9.0 要求 3.14+） | 运行已安装的 `windows-mcp.exe` 不直接依赖项目内的 Python |
| Node.js | 18+ | 仅 `scripts/wmcp.mjs` 需要，零第三方依赖 |
| PowerShell | 5.1+ | `scripts/uia.ps1`、`scripts/crop.ps1` 的运行环境 |
| DSH MCP 接入 | 可选 | 配好 `serverName: windows` 后可用 `mcp__windows__*`；不配也能用命令行脚本 |

普通用户权限即可。无 UIAccess 的进程不能访问更高完整性级别的窗口；UAC 安全桌面、锁屏、登录界面和需要用户确认的提权操作不属于本技能的自动化范围。

## 目录结构

```text
luzzy-windows-mcp/
├── SKILL.md
├── README.md
├── notice-source.md
├── references/
│   ├── 01-official-notes.md       # 官方资料、0.9.0 增量、Windows 安全边界与来源
│   ├── 02-tools-reference.md      # 20 个本地工具的参数、返回值与版本差异
│   ├── 03-vision-loop.md          # 截图、读图、坐标换算、放大与失败升级
│   ├── 04-usecases.md             # ALCOM / VCC / Unity Hub / Unity 编辑器 / 安装向导
│   └── 05-troubleshooting.md      # 安装自检、DSH 接入、已知坑与排错
├── scripts/
│   ├── wmcp.mjs                   # check / list / schema / call / shot
│   ├── uia.ps1                    # list-windows / foreground / dump / find / invoke / focus / text / value / click-xy
│   └── crop.ps1                   # 裁剪并放大截图局部
└── evals/evals.json               # 行为用例与触发词评估
```

## 5 分钟上手

从 `<TOOL_ROOT>` 运行：

```powershell
# 1) 不重启 DSH，直接验证服务端与工具数
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs check

# 2) 看有哪些窗口、谁在前台
powershell -NoProfile -ExecutionPolicy Bypass -File <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/uia.ps1 -Action list-windows

# 3) 读取一个明确窗口的元素与中心坐标
powershell -NoProfile -ExecutionPolicy Bypass -File <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/uia.ps1 -Action dump -Title "ALCOM" -Max 60

# 4) 截图并放大局部（输出写入任务临时目录）
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs shot --out <TASK_TMP>/shot.png
powershell -NoProfile -ExecutionPolicy Bypass -File <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/crop.ps1 -In <TASK_TMP>/shot.png -Out <TASK_TMP>/zoom.png -X 900 -Y 300 -W 500 -H 300 -Scale 3
```

PowerShell 5.1 向原生进程传递内联 JSON 时可能吞掉双引号。调用 Windows-MCP 时优先把参数写入 JSON 文件，再用 `--args-file`：

```powershell
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs call Snapshot --args-file <TASK_TMP>/snapshot.json
```

## 接入 DSH

在本机 DSH 的 profile 文件 `<DSH_HOME>/profiles/<profile>/cordis.patch.yml` 中合并 stdio MCP 条目；典型位置是 `<USERPROFILE>\.dsh\profiles\web\cordis.patch.yml`。示例只展示关键字段，实际条目要与当前 DSH 版本的 schema 一致：

```yaml
- insert:
    serverName: windows
    transport: stdio
    command: <USERPROFILE>\.local\bin\windows-mcp.exe
    args: ["serve"]
```

重启 DSH 后应出现 `mcp__windows__*`。工具没出现不等于服务端没装好：先用 `wmcp.mjs check` 验证服务端，再排查 profile 文件、日志和重启。不同安装方式使用的 `<DSH_HOME>` 可能不同，不要假定固定路径。

## 版本与工具数

| 项目 | 本机 0.8.5 | 官方 0.9.0 |
| --- | --- | --- |
| Windows-MCP 包 | 0.8.5 | 0.9.0（2026-11-22） |
| 工具 | 20 | 21，新增 `ControlStatus` |
| 截图区域/落盘 | 基础 `display` 与返回图片 | `Snapshot`/`Screenshot` 支持 `region` 与 `save_path` |
| 桌面控制协作 | 无新增门控 | 默认 `relaxed`：直接输入和 `App switch/resize` 需要桌面所有权 |
| `Type{clear:true}` | 旧实现 | 使用 Home、Shift+End、Backspace，不再使用 Ctrl+A |
| `PowerShell` | `command`、`timeout` | 增加 `max_output` 首尾截断 |

`serverInfo.version` 来自 FastMCP。包版本要从 `windows_mcp-*.dist-info/METADATA`、`pip show windows-mcp` 或安装记录读取。0.9.0 的详细差异见 `references/01-official-notes.md`。

## 安全

这类工具等于把整台电脑的鼠标键盘交给 Agent：能点到浏览器已登录账号、能改注册表、能读写文件。**没有沙箱**。

- 只操作已确认的目标窗口；重名窗口不自动选择，坐标动作前复核前台 `HWND` 与控件焦点。
- 登录、验证码、支付、卸载、不可逆删除和覆盖，先问用户。
- 锁屏、UAC 安全桌面、提权窗口、断开的 RDP 会话，停止自动化并交给用户。
- 远程 SSE/HTTP 必须认证、IP 白名单、TLS 和防火墙；不要暴露无认证服务。
- `windows-mcp install` 会注册登录计划任务，非用户明确要求不要使用。
- 只截取获准窗口或区域；密码字段不读取，外发截图前脱敏。剪贴板只在本任务确有必要时使用。
- 临时文件写入任务专用临时目录，并在收尾清理本任务创建的文件。
