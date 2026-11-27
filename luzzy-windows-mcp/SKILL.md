---
name: luzzy-windows-mcp
description: >-
  用 Windows-MCP（DSH 中的 mcp__windows__* 工具组，或 scripts/wmcp.mjs 命令行）直接操作本机 Windows 桌面：
  打开/切换窗口、点击、输入、快捷键、读取 UI Automation 控件、截图看图、读写文件与注册表、运行 PowerShell。
  适用于“帮我点这个界面 / 打开并操作 ALCOM、VCC、Unity Hub 或安装向导 / 看看屏幕上是什么 / 我卡在这个窗口了”
  这类只有 GUI 的桌面任务。只读网页正文、只需一条命令输出，或用户明确不要动电脑时，不要使用本技能。
---

# Windows-MCP：让 Agent 操作 Windows 桌面

本技能让 Agent 看见屏幕并操作鼠标键盘。首选 Windows UI Automation（UIA）元素树；元素树读不到时，切换到截图视觉闭环。界面能否被可靠读取取决于目标程序的无障碍实现，不取决于模型是否有视觉能力。

- 服务端：`<USERPROFILE>\.local\bin\windows-mcp.exe`，也可以用 `uvx windows-mcp serve` 临时启动。
- DSH 工具前缀：`mcp__windows__*`；没有出现时先检查连接配置，不要重复安装服务端。
- 辅助脚本：`scripts/wmcp.mjs` 调任意工具，`scripts/uia.ps1` 读单个窗口元素，`scripts/crop.ps1` 放大截图。
- 本技能只面向 Windows 10/11 的交互式桌面会话；服务会话或没有可见桌面的环境不适用。

## 前置条件

| 依赖 | 必需 | 说明 |
| --- | --- | --- |
| 操作系统 | Windows 10/11 | 需要已登录、未锁定的交互式桌面会话 |
| Windows-MCP | 0.8.5+（官方最新 0.9.0） | PyPI 包名 `windows-mcp`；0.9.0 要求 Python 3.14+ |
| Python | 安装/升级时需要（0.9.0 要求 3.14+） | 运行已安装的 `windows-mcp.exe` 不直接依赖项目内的 Python |
| Node.js | 18+ | 仅 `scripts/wmcp.mjs` 需要，零第三方依赖 |
| PowerShell | 5.1+ | `scripts/uia.ps1`、`scripts/crop.ps1` 的运行环境 |
| DSH MCP 接入 | 可选 | 配好 `serverName: windows` 后可用 `mcp__windows__*`；不配也能用命令行脚本 |

普通用户权限即可。不要为了绕过 UAC 给 Windows-MCP 或 Agent 提权：无 UIAccess 的进程不能访问更高完整性级别（IL）的窗口，UAC 安全桌面和锁屏也不属于普通可自动化桌面。

## 版本口径

先区分三个数字，否则很容易误报：

| 项目 | 本机基线（2026-11-25） | 官方最新（2026-11-25） |
| --- | --- | --- |
| Windows-MCP 包版本 | 0.8.5 | 0.9.0（2026-11-22 发布） |
| `wmcp check` 的 `serverInfo.version` | 4.1.6 | 这是 FastMCP 框架版本，不是 Windows-MCP 包版本 |
| 工具数量 | 20 | 21（新增 `ControlStatus`） |

核对本机包版本：

```powershell
Get-Content "$env:APPDATA\uv\tools\windows-mcp\Lib\site-packages\windows_mcp-*.dist-info\METADATA" |
  Select-String '^Version:'
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs check
```

`wmcp check` 适合确认服务端能握手、列出工具；包版本要看 `dist-info`、`pip show windows-mcp` 或安装器记录。不要只凭 `serverInfo.version` 宣称 Windows-MCP 是 4.x。

## 一、三条铁律

1. **先看清楚，再动手。** 不许凭猜测点坐标。操作前至少执行一次 `uia.ps1 -Action dump` 拿到元素清单，或截图实际看一眼。
2. **只碰自己的目标窗口。** 坐标点击是“点屏幕上那个点”，不认窗口。点击前必须确认目标窗口在最前面：`uia.ps1 -Action focus` 后用 `-Action foreground` 复核，并确认坐标落在目标窗口矩形内。用户正在编辑的窗口、聊天窗口、登录态页面一律不碰。
3. **尽力自己搞定，卡住才问用户。** 需要账号密码、短信/扫码验证、支付、不可逆删除或覆盖，或连续两种方法失败时，停下来把界面原样告诉用户，由用户决定。

## 二、选哪条路

| 情况 | 走哪条路 |
| --- | --- |
| 打开程序、切窗口、找窗口 | `uia.ps1 -Action list-windows / focus`，或 `App{mode:"switch"}` |
| 标准 Win32/Qt/UWP 控件，元素有名字 | 先 `uia.ps1 -Action dump -Title "..."`；支持 Pattern 时优先 `invoke`/`value`，`value` 必须显式传 `-Value`，读取文本用 `text`；否则取唯一元素的 center 坐标再 `Click{loc:[x,y]}` |
| 自绘界面：Electron、Tauri、WebView2、Unity 编辑器、游戏、部分安装器 | 元素树可能为空或只有外壳，改用 `Screenshot` + `read_image` + `crop.ps1`，点击后再次截图确认 |
| 只想知道屏幕当前内容 | `Screenshot{}`；需要元素 id 时才用 `Snapshot{use_ui_tree:true}` |
| 读窗口文字 | `uia.ps1 -Action text -Title "..."`；读不到就截图 |
| 网页正文 | 用 anysearch 的 search/extract，不要依赖 `Scrape{use_dom:true}` |
| 核对版本或工具清单 | `wmcp.mjs check`、`wmcp.mjs schema <Tool>`、包元数据 |
| UAC 弹窗、锁屏、登录安全桌面、管理员权限窗口 | 停止自动化，交给用户 |

`Snapshot` 会遍历 UI 树，可能很慢。本机 0.8.5 实测全桌面遍历约 250 秒；0.9.0 已改为对无响应的窗口跳过并继续，必要时用 `WINDOWS_MCP_EXCLUDE_PROCESSES` 排除卡顿程序。只要坐标或画面时优先 `Screenshot`。

## 三、视觉闭环：看、点、再看

1. 用 `Screenshot{}` 取图；如果只需要某块区域，0.9.0 可传 `region:[left,top,right,bottom]`，它优先于 `display`。
2. 用 `read_image` 打开返回的图片，真的看图。只看文字摘要等于没看。
3. 从图中读出目标控件的图像坐标。
4. 按下面的公式换算成屏幕坐标：

   ```text
   screen_x = origin_x + image_x × (capture_width  / image_width)
   screen_y = origin_y + image_y × (capture_height / image_height)
   ```

   `origin_x/origin_y` 是截图中图像像素 `(0,0)` 对应的屏幕坐标，由工具响应给出；`capture_width/height` 是实际捕获区域尺寸。**图像左上角不一定是屏幕 `(0,0)`**，多显示器、负坐标副屏和 `region` 截取时尤其不能省略原点。
5. 点击后重新截图确认结果，再执行下一步。绝不允许盲连点三次。

需要放大局部时：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/crop.ps1 `
  -In shot.png -Out zoom.png -X 800 -Y 400 -W 500 -H 300 -Scale 3
```

`X/Y/W/H` 是原图矩形，`-Scale 3` 放大三倍；一次裁 300～600 px 见方最合适。需要粗估坐标时，可给 `Screenshot` 或 `Snapshot` 传 `width_reference_line:10, height_reference_line:10` 叠加网格。

多显示器和缩放：

- 先用 `DisplayInventory{}` 看显示器数量、`bounds`、`work_area`、`effective_dpi`、`scale`；`display` 使用从 0 开始的显示器索引。
- 主屏原点通常为 `(0,0)`，但副屏和 `region` 截图原点可以不同；不要假设当前图像原点就是主屏原点。
- 不要混用逻辑像素和物理像素。UI Automation 客户端需要 DPI 感知；`uia.ps1` 启动时调用 `SetProcessDPIAware()`，在 125%/150% 缩放下仍建议先截图核对一次坐标。

## 四、常用动作配方

```text
# 启动（launch 只查开始菜单名；路径不确定时先用 launch_executable）
App{mode:"launch_executable", executable:"<ABSOLUTE_EXE>", args:["<TASK_TMP>/note.txt"], cwd:"<ABSOLUTE_CWD>"}
App{mode:"switch", name:"ALCOM"}                         # 切窗口，可从最小化恢复
App{mode:"resize", name:"ALCOM", window_loc:[100,100], window_size:[1280,800]}

# 等窗口或文字出现（比 sleep 稳）
WaitFor{condition:"element_exists", text:"安装", window_name:"ALCOM", timeout:20}
WaitFor{condition:"text_exists", text:"完成", timeout:30}

# 点击、输入、快捷键、滚动、拖拽
Click{loc:[640,360], clicks:1}                           # clicks:0 悬停，1 单击，2 双击
Type{loc:[640,360], text:"...", clear:true, press_enter:true}
Shortcut{shortcut:"ctrl+s"}
Scroll{loc:[640,360], type:"vertical", direction:"down", wheel_times:5}
Move{from_loc:[100,200], loc:[400,500], drag:true}

# 系统信息与文件
Process{mode:"list", sort_by:"memory", limit:20}
FileSystem{mode:"list", path:"<ABSOLUTE_DIR>"}
Clipboard{mode:"get"}
Registry{mode:"get", path:"HKCU:\Software\Classes\unityhub\shell\open\command", name:"(default)"}
PowerShell{command:"Get-Process ALCOM | Select-Object Path", timeout:30}

# 仅 0.9.0：查看/交还桌面控制权
ControlStatus{release:true}
```

`FileSystem` 的相对路径通常以桌面为基准；操作工作区文件一律传绝对路径。`Type` 的 `clear` 在 0.9.0 使用 Home、Shift+End、Backspace 清空，不再使用 Ctrl+A，并在能读回文本时报告失焦或清空结果。

## 五、安全与边界

- 这等于把整台电脑的鼠标键盘交给 Agent：能点到浏览器已登录账号、能改注册表、能读写文件。**没有沙箱**。
- Windows-MCP 不是提权工具。无 UIAccess 时只能访问同级或更低完整性级别的进程；UAC 安全桌面、锁屏和高权限窗口应交给用户操作。不要尝试关闭 UAC、修改安全策略或绕过 UIPI。
- 桌面被锁定、出现 UAC 对话框、RDP 窗口最小化、屏保启动、目标程序以管理员运行时，模拟输入可能失败。先恢复普通交互桌面，再继续。
- 远程 HTTP/SSE 模式默认只应监听回环地址。确需跨机访问时，必须同时使用认证（`--auth-key` 或 OAuth）、`--ip-allowlist`、TLS 和防火墙；不要用 `--allow-insecure-remote` 把无认证服务暴露到网络。
- 注册表写操作、文件删除、覆盖安装、卸载和不可逆操作，先问用户。
- 登录、验证码、支付、账号安全确认交给用户。不要读取、记录、输入或外传用户的密码、验证码和剪贴板隐私内容。
- 不要用 `Notification` 频繁打扰用户；不要安装开机自启。`windows-mcp install` 会注册登录计划任务，非用户明确要求不要使用。
- 临时截图和中间文件写入任务专用临时目录，任务结束清理自己创建的文件。

## 六、和其它工具的分工

| 任务 | 该用谁 |
| --- | --- |
| 读网页正文、查资料 | anysearch 的 search/extract，不是本技能 |
| 操作已登录网页 | 优先有独立浏览器会话的工具；只有桌面级动作才用本技能 |
| Unity 工程内部：场景、组件、材质、脚本 | `unity-mcp`（`mcp__unity__*`），不要用模拟点击改工程 |
| Unity 面板、构建确认、上传确认 | 本技能；登录和上传确认仍归用户 |
| ALCOM / VCC / Unity Hub 界面 | 本技能；VPM 层优先 `vrc-get` 命令行 |
| 文件内容批处理 | 优先 `FileSystem`/`PowerShell`，不要用 GUI 点击代替可脚本化操作 |
| B 站视频、字幕、评论 | 对应的 bili 技能，不是本技能 |

## 七、自检清单

1. 目标窗口还是我操作的那个吗？用户原来的窗口有没有被改动、关闭或留在最小化？
2. 我建的临时窗口、临时文件、临时截图都关闭或删除了吗？
3. 需要用户知道的结果说清楚了吗：改了哪个文件、点了哪个按钮、当前停在哪个界面？
4. 有没有把 FastMCP 的 `serverInfo.version` 误当成 Windows-MCP 包版本？
5. 如果目标程序已经升级到 0.9.0，是否需要检查 `ControlStatus` 并 `release:true` 交还桌面？

## 八、参考文件

- `references/01-official-notes.md`：官方资料、0.9.0 增量、Windows 安全边界与来源链接
- `references/02-tools-reference.md`：20 个本地工具的参数、返回值、版本差异与实测备注
- `references/03-vision-loop.md`：截图识别、坐标换算、放大与失败升级
- `references/04-usecases.md`：ALCOM / VCC / Unity Hub / Unity 编辑器 / 安装向导 / 登录页
- `references/05-troubleshooting.md`：安装自检、DSH 接入、已知坑与排错
- `scripts/wmcp.mjs`、`scripts/uia.ps1`、`scripts/crop.ps1`：三个零依赖辅助脚本
