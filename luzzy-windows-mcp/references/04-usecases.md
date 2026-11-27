# 实战配方

每个配方都先确认目标窗口、用户授权和普通桌面会话。能脚本化的操作优先走 CLI；只有 GUI 独有功能才模拟点击。以下 `scripts/...` 相对路径均以本技能目录为工作目录。

## 0. 通用起手式

```powershell
# 有哪些窗口、哪个在前台
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uia.ps1 -Action list-windows

# 恢复并置前唯一目标，脚本会复核前台 HWND
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uia.ps1 -Action focus -Title "<唯一窗口标题>"

# 元素 + 中心坐标；自绘界面可能为空
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uia.ps1 -Action dump -Title "<唯一窗口标题>" -Max 80

# 树读不到就截图；必须打开图像实际观察
Screenshot{} -> read_image -> scripts/crop.ps1
```

重名窗口、重名控件不要继续操作。先补充完整标题、PID 或父容器；`uia.ps1` 也会拒绝歧义命中。

## 1. ALCOM（Tauri / WebView2）

- 目标：安装或更新 VPM 包、打开工程、添加仓库。
- 启动：使用 `App{mode:"launch_executable", executable:"<VRCHAT_ROOT>/tools/ALCOM/ALCOM.exe"}`；路径必须展开为实际绝对路径。
- 等待：用 `WaitFor{condition:"element_exists", text:"Projects", window_name:"ALCOM", timeout:30}`。
- 操作：元素树能读到就按唯一名称/角色调用；Tauri 内容区读不到时截图、放大、估算坐标，点击后再次截图。
- 替代：VPM 层优先 `vrc-get` 命令行执行 install/update/outdated/repo list；只有 GUI 独有功能才点界面。
- 注意：ALCOM 与 VCC 可能共享 settings.json，改一个会影响另一个；单实例程序再次启动可能直接退出。

## 2. Unity Hub 登记编辑器

- 目标：把 `<VRCHAT_ROOT>/tools/Unity/2022.3.22f1/Editor/Unity.exe` 加进 Hub。
- 步骤：启动 Hub → 打开 Installs → Add / Locate → 在文件对话框中输入完整路径 → 确认 → 重新检查编辑器列表。
- 文件对话框可用 Ctrl+L 或直接粘贴路径；中文路径先评估剪贴板覆盖风险，再用 `Clipboard{mode:"set"}` + Ctrl+V。
- Hub 是 Electron 应用，元素树可能不完整，优先截图定位。启动秒退时先检查进程环境是否带 `ELECTRON_RUN_AS_NODE=1`，不要反复盲点。

## 3. Unity 编辑器面板

- 工程内容（场景、组件、材质、脚本、Console）优先 `unity-mcp`；不要用模拟点击改工程。
- 只有 unity-mcp 覆盖不到的面板、向导和确认框才使用本技能。
- Unity 主要界面自绘，元素树通常读不到：截图 → 放大 → 点击 → 再截图。
- 构建流程从 `VRChat SDK -> Show Control Panel` 进入；首次登录、授权和上传确认由用户完成。

## 4. 安装向导（NSIS / Inno / MSI）

- 标准控件：`uia.ps1 -Action dump -Title "安装"` 读取下一步、我接受、安装、完成；元素启用且唯一时才调用。
- 页面切换：用 `WaitFor{condition:"element_exists", text:"完成", timeout:30}` 等待真实状态。
- 安装目录和许可协议属于高影响操作：目录写入前确认目标，许可条款需要用户确认时暂停。
- 想省掉界面：确认安装器官方支持静默参数后再用。NSIS 常见 `/S /D=<TARGET_DIR>`，Inno/MSI 参数不同，不要凭猜。
- 结束后检查安装目录和进程，不把“点击完成”当作安装成功。

## 5. 登录 / 验证码 / 扫码

- 需要账号密码、短信/邮箱验证码、扫码或账号安全确认时，把目标窗口置前，然后停下来请用户处理。
- 不读取、记录、输入或外传用户密码和验证码；`IsPassword=true` 的控件不读取。
- UAC 弹窗、锁屏和 Windows 登录安全桌面不属于普通可自动化桌面，直接交给用户。

## 6. 已登录浏览器页面

- 优先使用带独立浏览器会话的工具，避免抢用户的物理鼠标和焦点。
- 只有桌面级操作才用 Windows-MCP：`App{mode:"switch", name:"<唯一浏览器窗口名>"}` → 截图确认标签页 → 点击。
- 不关闭用户原有标签页或窗口；只清理本任务自己创建的页面。
- 网页正文读取优先 anysearch extract，不要把桌面自动化当网页抓取器。

## 7. 文件对话框（另存为 / 打开文件）

- 路径输入框：确认是文件名字段而不是搜索框 → `Click{loc:[x,y]}` → `Type{text:"<TARGET_DIR>/file.txt", clear:true}` → Enter。
- 中文路径：先评估剪贴板内容是否敏感，再用 `Clipboard{mode:"set"}` + Ctrl+V。
- 点击“保存/打开”前再次核对文件名、完整目录和是否覆盖；写入后读回文件或检查最终路径。
- 符号链接或重解析点可能让目标超出预期目录，重要写入要核实最终路径。

## 8. 创建自己的测试窗口

- 使用唯一文件名，例如 `<TASK_TMP>/note-<时间戳>.txt`，避免 `resize` 或 `switch` 命中用户同名窗口。
- 启动：`App{mode:"launch_executable", executable:"<ABSOLUTE_NOTEPAD_EXE>", args:["<TASK_TMP>/note-<时间戳>.txt"]}`。
- 验证：截图确认是自己的窗口 → 输入测试文本 → Ctrl+S → 读回文件逐字符核对。
- 收尾：关闭自己的窗口，删除本任务创建的测试文件；不要清理用户原有内容。
