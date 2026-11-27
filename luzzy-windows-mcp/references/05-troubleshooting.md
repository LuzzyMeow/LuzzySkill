# 安装自检与排错

## 1. 确认服务端与包版本

```powershell
Test-Path "$env:USERPROFILE\.local\bin\windows-mcp.exe"
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs check
Get-Content "$env:APPDATA\uv\tools\windows-mcp\Lib\site-packages\windows_mcp-*.dist-info\METADATA" |
  Select-String '^Version:'
```

`wmcp check` 打印 `serverInfo`、协议和工具数。本机 0.8.5 的 `serverInfo.version: 4.1.6` 是 FastMCP 框架版本，不是 Windows-MCP 包版本；真实包版本看 `METADATA`。

没装时安装：

```powershell
uv tool install windows-mcp
# 或临时运行，不写入 uv 工具环境
uvx windows-mcp serve
```

0.9.0 要求 Python 3.14+。本机 pypi 直连较慢时，可按网络环境设置镜像；镜像不是必需条件：

```powershell
$env:UV_DEFAULT_INDEX = "https://pypi.tuna.tsinghua.edu.cn/simple"
uv tool install windows-mcp
```

`windows-mcp install` 会注册登录计划任务。非用户明确要求不要使用；需要卸载时使用上游提供的 `windows-mcp uninstall`。

## 2. 接入 DSH

- 当前安装的真实 profile 文件在本机为 `<USERPROFILE>\.dsh\profiles\web\cordis.patch.yml`。
- 旧文档中的 `%APPDATA%\dsh-desktop\harness\profiles\web\cordis.patch.yml` 不代表所有安装，不能作为固定路径。
- 在 `<DSH_HOME>/profiles/<profile>/cordis.patch.yml` 合并 stdio 条目：

```yaml
- insert:
    serverName: windows
    transport: stdio
    command: <USERPROFILE>\.local\bin\windows-mcp.exe
    args: ["serve"]
```

- 改完重启 DSH，工具前缀应为 `mcp__windows__*`。
- 服务端和接入是两个独立问题：先用 `wmcp.mjs check` 确认服务端，再检查 profile 文件、日志和重启。

## 3. 版本相关排错

| 症状 | 原因 / 解法 |
| --- | --- |
| `wmcp check` 显示 4.1.6，但 PyPI 不是该版本 | `serverInfo.version` 是 FastMCP；Windows-MCP 包版本看 `windows_mcp-*.dist-info/METADATA` |
| 0.9.0 安装失败，提示 Python 版本 | 0.9.0 要求 Python 3.14+；不要通过降级安全组件来绕过 |
| 调用 `ControlStatus` 提示 no such tool | 本机是 0.8.5；0.9.0 才新增该工具 |
| 0.9.0 的 `Snapshot` 不返回图片 | 显式设置 `use_vision:true` 或 `save_path`；只设 `use_ui_tree:false` 不保证出图 |
| `region` 报越界 | `region` 是虚拟桌面坐标 `[left,top,right,bottom]`；用 `DisplayInventory` 核对布局，负坐标是合法的 |

## 4. 参数与定位问题

| 症状 | 原因 / 解法 |
| --- | --- |
| `Unexpected keyword argument` / pydantic 校验错 | 用 `wmcp.mjs schema <Tool>` 查询当前版本 schema。`Process` 没有 `filter_name`；0.8.5 的 `Snapshot.display` 必须是数组 |
| `App launch` 找不到程序 | 开始菜单没有该名称；用 `mode:"launch_executable"` 和实际绝对路径 |
| `uia.ps1` 报 ambiguous window | 多个窗口命中；补充完整标题或 PID，不要静默取最大窗口 |
| `uia.ps1 invoke/value` 报 ambiguous element | 多个元素命中；补充唯一名称、AutomationId 或父容器 |
| `element disabled` | `IsEnabled=false`；等待条件满足或让用户处理，不绕过禁用状态 |
| `element offscreen` | 滚动或展开后重新查询；`IsOffscreen` 不表示被遮挡 |
| 窗口标题为空 | 用 `-Title "<进程名>"`；脚本标题未命中时会按进程名退化 |
| 前台切换失败 | `SetForegroundWindow` 可能失败；检查最小化、锁定和用户正在操作，不继续发键 |
| `Cannot convert value "∞" to type "System.Int32"` | 某些顶层窗口矩形是 ±∞；当前 `uia.ps1` 用 `N()` 兜底 |
| `Cannot overwrite variable PID because it is read-only` | PowerShell 变量名不区分大小写，`$pid` 是保留变量；脚本内部已避开 |

## 5. 等待、截图与点击

| 症状 | 原因 / 解法 |
| --- | --- |
| `WaitFor{active_window}` 或 `focused_element` 超时 | 本机 0.8.5 曾出现恒空；用 `uia.ps1 -Action foreground`，不要把环境现象写成版本通病 |
| `Scrape{use_dom:true}` 报 `No DOM information found` | 先在受支持浏览器打开 URL；网页正文优先 anysearch extract |
| 截图只有文字摘要 | 图片在 MCP 图片块或附件中；用 `read_image` 打开路径实际查看 |
| `Snapshot{use_ui_tree:true}` 很慢 | 用 `Screenshot` 或单个窗口的 `uia.ps1`；0.9.0 可用 `WINDOWS_MCP_EXCLUDE_PROCESSES` 排除卡顿程序 |
| 点击后没反应 | 顺序检查：前台窗口 → 控件焦点 → 启用/离屏状态 → 遮挡 → 动画/加载 → DPI 与捕获原点 |
| 多屏点击命中错误位置 | 图像坐标未加捕获原点，或混用了逻辑/物理像素；按 `screen = image×ratio + origin` 重算 |
| `wmcp.mjs call` 参数被吃掉 | PowerShell 5.1 可能吞掉内联 JSON 双引号；改用 `--args-file` |
| 输入焦点跳到别的窗口 | 立即停止输入，截图核对前台和焦点；不要继续发送剩余内容 |
| `Type{clear:true}` 行为与旧版不同 | 0.9.0 改为 Home、Shift+End、Backspace；以当前版本结果为准 |

## 6. 权限与会话

| 症状 | 原因 / 解法 |
| --- | --- |
| 鼠标/键盘无效果，目标以管理员运行 | UIPI 阻止低完整性进程操作高完整性 UI；交用户处理，不提权重试 |
| UAC 安全桌面不可见或不可操作 | Windows-MCP 不是 UIAccess 辅助技术；交用户点击 |
| 锁屏、屏保、RDP 最小化或断连时失败 | 恢复已解锁的交互桌面；断开会话交给用户 |
| 远程连接未认证被拒绝 | 非回环 HTTP 需要 `--auth-key`/OAuth、IP 白名单和 TLS |
| 剪贴板写入间歇失败 | 其它程序可能持有剪贴板；等待后重试一次，仍失败就改用非剪贴板路径 |

## 7. 收尾清理

```powershell
# 只检查本任务专用临时目录，不清理整个 Temp 根目录
Get-ChildItem <TASK_TMP> -Force
```

确认自己创建的窗口、截图、JSON 参数文件、测试文件都已清理；用户原有窗口、标签页、文件和剪贴板不要擅自重置。0.9.0 任务结束或等待用户前执行 `ControlStatus{release:true}`。
