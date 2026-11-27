# 官方资料、版本增量与 Windows 边界

资料复核日期：2026-11-25。本文把上游事实、微软平台约束和本机 0.8.5 观察分开记录；本机观察不外推为所有 Windows-MCP 版本的普遍行为。

## 1. 版本核对

| 项目 | 本机可验证事实 | 官方事实 |
| --- | --- | --- |
| Windows-MCP 包 | uv 工具目录中的 `windows_mcp-0.8.5.dist-info/METADATA` 为 0.8.5 | PyPI 最新为 0.9.0；GitHub release tag `v0.9.0`，2026-11-22 |
| 运行环境 | 已安装 `windows-mcp.exe` 可握手 | 0.9.0 要求 Python 3.14+，支持 Windows 10/11 |
| 工具数 | `wmcp.mjs check` 返回 20 | 0.9.0 为 21，新增 `ControlStatus` |
| `serverInfo.version` | 4.1.6 | 这是 FastMCP 框架版本，不能当作 Windows-MCP 包版本 |
| 协议 | 本机客户端用 `2024-11-05` 握手成功 | 协议版本和包版本是独立概念 |

本机核对命令：

```powershell
Get-Content "$env:APPDATA\uv\tools\windows-mcp\Lib\site-packages\windows_mcp-*.dist-info\METADATA" |
  Select-String '^Version:'
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs check
```

## 2. 0.9.0 相对本机 0.8.5 的增量

以下来自 0.9.0 的官方 README、release notes 和 tag 源码，不是本机升级后的实测结果。

### 2.1 桌面控制协作

- 默认启用桌面控制，策略为 `relaxed`。
- `Click`、`Type`、`Scroll`、`Move`、`Shortcut`、`MultiSelect`、`MultiEdit`，以及 `App` 的 `switch` 和 `resize`，需要桌面所有权。
- 新工具 `ControlStatus(release: bool = false)` 读取控制者、策略和等待状态；`release:true` 交还桌面。
- 控制协作是防误触和用户接管机制，不是权限隔离，也不保证独占。已经启动的 `PowerShell` 或 `App launch` 不会因用户接管而被取消。
- 首次接管前有确认倒计时，默认 10 秒。物理鼠标/键盘输入可将控制权交还用户；任务结束或等待用户前应主动 `ControlStatus{release:true}`。

### 2.2 Snapshot / Screenshot

- `Snapshot` 默认 `use_ui_tree:true`、`use_vision:false`、`use_annotation:true`。只把 `use_ui_tree` 设为 `false` 不保证返回图片。
- `Snapshot` 要图像时使用 `use_vision:true`；设置 `save_path` 会自动打开 `use_vision` 并保存 PNG。
- `Snapshot` 与 `Screenshot` 增加 `region:[left,top,right,bottom]`，使用虚拟桌面像素坐标；`region` 优先于 `display`，越界会报错而不是静默改截别处。
- `save_path` 必须是绝对文件路径；已有文件不会被覆盖。
- `display` 使用从 0 开始的活动显示器索引；0.9.0 同时接受数组或 JSON 字符串。
- `Screenshot` 走截图优先路径，跳过 UI 树提取，默认不标注。
- 图像有 1920×1080 的硬上限；返回图可能被缩小。
- **坐标契约**：图像左上角不一定是屏幕 `(0,0)`。屏幕坐标 = 图像坐标 ×（捕获尺寸 / 显示尺寸）+ 图中 `(0,0)` 的屏幕坐标。0.9.0 的 release notes 明确包含“把捕获原点加入 image-to-screen 转换”的修复。

### 2.3 输入、等待与命令输出

- `Click` 必须提供 `loc` 或整数 `label`；默认左键单击，`clicks:0` 是悬停。
- `Type` 必填 `text`，默认 `clear:false`、`press_enter:false`、`caret_position:"idle"`。
- `Type{clear:true}` 在 0.9.0 使用 Home、Shift+End、Backspace，不再使用 Ctrl+A；能读回文本时报告清空方式和结果，失焦时给出警告。
- `Scroll` 使用 `type:"vertical"|"horizontal"` 与 `direction:"up"|"down"|"left"|"right"`；1 个 wheel 约 3～5 行。
- `WaitFor` 默认 `timeout:10` 秒、`interval:0.25` 秒，条件为 `text_exists`、`active_window`、`element_exists`、`element_enabled`、`focused_element`；超时上限 120 秒、轮询间隔上限 5 秒。
- `PowerShell` 增加 `max_output:20000`；0 表示不截断，否则按字符数保留首尾并标记中间截断。超时单独标记 `timed out`，独立启动的程序可能继续运行。

### 2.4 遍历与远程服务

- 0.9.0 对遍历期间关闭的窗口跳过后继续，不再无限等待；无响应的窗口也会被跳过并记录。
- `WINDOWS_MCP_EXCLUDE_PROCESSES` 可按进程名精确排除 UIA 遍历；`WINDOWS_MCP_MAX_TREE_ELEMENTS` 可限制树大小。排除是缓解措施，不是完整隔离。
- 默认 stdio 启动命令是 `uvx windows-mcp serve`。
- SSE 默认端口 8000、路径 `/sse`；streamable HTTP 默认 `/mcp`。默认监听回环地址。
- 非回环 HTTP 需要认证。可用 `--auth-key` Bearer Token、`--ip-allowlist`、TLS 证书；OAuth 2.0 PKCE 的回调也必须限制为回环地址。
- `--tools` 启用白名单，`--exclude-tools` 屏蔽高风险工具。对外服务必须同时配置防火墙和 TLS。
- `windows-mcp install` 注册登录计划任务，不是普通一次性安装命令。

`main` 分支的未发布改动不能写成 0.9.0 能力，例如 `WINDOWS_MCP_MAX_IMAGE_SIZE` 和仍在演进的 OAuth 修正。

## 3. UIA 定位规则

微软的 UIA 文档说明：UIA 通过 `UIAutomationCore.dll` 在客户端与提供程序之间跨进程通信；旧 MSAA（`IAccessible`）可以经代理暴露。UIA 不支持通过 `Run as` 启动的不同用户进程之间的通信。

对自动化定位的直接约束：

- `ControlType` 只是角色，例如 Button、Edit、ListItem；控件能力由 Pattern 表示。按意图选择 Invoke、Toggle、SelectionItem、ExpandCollapse、Value、Text 等 Pattern。
- `Name` 可能本地化、为空或重名；`AutomationId` 可能缺失，只保证在同级容器内语义上应唯一，不保证跨版本稳定。
- 窗口、PID、父容器和子元素都可能变化。界面变化后重新查询，不要缓存旧元素长期使用。
- 元素树为空时先检查脚本过滤、虚拟化列表和程序是否有无障碍提供器；不要立刻断言整个程序不可自动化。
- 只有唯一命中才操作。重名窗口或重名按钮应让用户补充窗口标题、进程或上级容器，不能静默取第一项或最大项。

## 4. 可点性、虚拟桌面与 DPI

- `IsEnabled=false` 时，其子项也应视为禁用；不能只点父按钮。
- `IsOffscreen` 表示滚出视图或折叠，不表示被其它窗口遮挡。滚出先滚动，折叠先展开，再重新查询。
- UIA 矩形是物理屏幕坐标；矩形中心仍可能被装饰层、覆盖层或无效命中区域挡住。中心坐标只是候选，点击前仍需复核前台和视觉结果。
- 主显示器通常以 `(0,0)` 为原点；副屏在主屏左侧或上方时，虚拟桌面坐标可为负。
- Windows 图形坐标可能被调用线程的 DPI 上下文虚拟化。UIA 客户端应声明 DPI 感知；自写定位线程使用 Per-Monitor V2，并处理 `WM_DPICHANGED`。
- 已经拿到 UIA 物理矩形时，不要再次乘 DPI 缩放。只有对图像预览坐标做还原，并加上裁剪偏移和捕获原点。
- 低层鼠标 `SendInput` 使用绝对坐标时，需要正确处理 `MOUSEEVENTF_VIRTUALDESK`，否则可能只映射主屏。

## 5. 焦点、输入与权限边界

- `SetForegroundWindow` 可能失败；是否最小化应使用 `IsIconic` 或 `WindowPattern.Current.WindowVisualState`，不要只用空矩形判断。
- 发键前复核前台 `HWND` 和控件焦点。如果修饰键仍按住，先等待释放，再发送组合键。
- `SendInput` 返回的是入队事件数，不代表目标接受了输入，也不能揭示 UIPI 是否拦截。发送后必须核验目标状态。
- 普通 UIA 客户端不能驱动更高完整性级别的 UI。`UIAccess` 是受限辅助技术例外：需要签名、安全安装位置和适当完整性；即使使用 UIAccess，也不能访问 SYSTEM 完整性的 UAC 安全桌面。
- UAC 弹窗默认出现在安全桌面。遇到锁屏、UAC、断开的 RDP 会话或管理员权限窗口，停止自动化，交给用户；不要降低 UAC、改 ACL 或尝试提权重试。
- 微软记录：锁定桌面、UAC 对话框、最小化 RDP 窗口、管理员模式目标、屏保等都可能使模拟输入或 UIA 失败。恢复普通交互桌面后再试。

## 6. 数据最小化

- 截图优先选择获准窗口或区域，不要默认采集整个桌面。
- 剪贴板可能保留历史并跨设备同步；密码和验证码不走剪贴板。
- `IsPassword=true` 的控件不读取、不回显。截图外发前脱敏。
- 文件写入要核实最终路径，防止符号链接或重解析点把写入带到范围外；注册表写入要核实键、值名、数据类型以及 32/64 位视图。
- 只请求任务必需的访问权限；权限被拒绝时停止，不修改 ACL 或安全策略来绕过。

## 7. 无障碍验收方法

自动化脚本之外，关键流程还应在独立测试窗口完成人工验证：

1. 用 Inspect/Accessibility Insights 检查名称、角色、状态和 Pattern。
2. 用 Tab / Shift+Tab 检查焦点顺序，用 Enter / Space 验证动作。
3. 用讲述人复核关键流程的名称、角色和状态。
4. 验证实际结果，而不是仅相信工具返回“已点击”。

## 8. 来源清单

以下均为官方或上游一手资料，访问日期为 2026-11-25。

- Windows-MCP README：<https://github.com/CursorTouch/Windows-MCP/blob/v0.9.0/README.md> — 安装、Python 3.14、工具表、桌面控制、远程认证、`region`/`save_path`、环境变量。
- Windows-MCP v0.9.0 Release：<https://github.com/CursorTouch/Windows-MCP/releases/tag/v0.9.0> — 发布日期、捕获原点修复、截图释放、窗口遍历修复等。
- Windows-MCP v0.9.0 Snapshot 源码：<https://github.com/CursorTouch/Windows-MCP/blob/v0.9.0/src/windows_mcp/tools/snapshot.py> — Snapshot/Screenshot 参数、坐标契约、PNG 保存行为。
- Windows-MCP v0.9.0 ControlStatus 源码：<https://github.com/CursorTouch/Windows-MCP/blob/v0.9.0/src/windows_mcp/tools/control_status.py> — `release:false` 默认值及控制状态返回。
- PyPI `windows-mcp`：<https://pypi.org/project/windows-mcp/> — 包版本与 Python 要求。
- Microsoft Learn：UI Automation Overview：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-uiautomationoverview>
- Microsoft Learn：Automation Element Property Identifiers：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-automation-element-propids>
- Microsoft Learn：UI Automation Control Pattern Overview：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-controlpatternsoverview>
- Microsoft Learn：Using UI Automation to Support Virtualized Items：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-workingwithvirtualizeditems>
- Microsoft Learn：The Virtual Screen：<https://learn.microsoft.com/zh-cn/windows/win32/gdi/the-virtual-screen>
- Microsoft Learn：High DPI Desktop Application Development on Windows：<https://learn.microsoft.com/zh-cn/windows/win32/hidpi/high-dpi-desktop-application-development-on-windows>
- Microsoft Learn：SetForegroundWindow：<https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow>
- Microsoft Learn：IsIconic：<https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-isiconic>
- Microsoft Learn：SendInput：<https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-sendinput>
- Microsoft Learn：MOUSEINPUT：<https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-mouseinput>
- Microsoft Learn：Security Considerations for Assistive Technologies：<https://learn.microsoft.com/zh-cn/windows/win32/winauto/uiauto-securityoverview>
- Microsoft Learn：How User Account Control Works：<https://learn.microsoft.com/zh-cn/windows/security/application-security/application-control/user-account-control/how-it-works>
- Microsoft Learn：UIPI Issues with UI and Browser Automation Actions：<https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-automate/desktop-flows/ui-automation/uipi-issues>
- Microsoft Learn：Accessibility Testing：<https://learn.microsoft.com/zh-cn/windows/apps/design/accessibility/accessibility-testing>
- Accessibility Insights for Windows：<https://accessibilityinsights.io/docs/windows/overview/>

## 9. 验证边界

- 本机只安装并实测 Windows-MCP 0.8.5；0.9.0 的安装、21 工具清单和 GUI 行为**NOT_RUN**，只做了官方文档和 tag 源码核对。
- 微软 UIA/DPI/UIPI 规则是平台约束；某个具体 Windows-MCP 版本是否实现 DPI-aware、是否处理虚拟桌面鼠标标志，需要按版本代码或实测确认。
- 本机 0.8.5 的“Snapshot 约 250 秒”“WaitFor 的前台条件为空”属于环境观察，不应写成 0.9.0 或所有系统的普遍结论。
- 可访问性、控件名称和虚拟化行为因应用而异；文档规则不能代替对当前窗口的复核。
