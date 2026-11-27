# 视觉识别详细打法

UIA 元素树是首选，但自绘界面、虚拟化列表和无障碍提供器不完整的程序会读不到。失灵时切换到“截图 → 读图 → 还原坐标 → 点击 → 再截图”的闭环；任何一步都没有真实观察，就不要继续点击。

## 1. 先排除 UIA 定位错误

元素树为空或读不到时，按顺序检查：

1. 窗口是否选错：标题、PID、父容器是否唯一？
2. 脚本是否过滤太严：`uia.ps1 -Action dump -Max 500` 看是否被最大数量截断？
3. 是否虚拟化：列表只呈现可视行，先滚动到目标区域再重新查询。
4. 元素是否禁用或不可见：`IsEnabled=false` 不操作；`IsOffscreen` 先滚动或展开。
5. 是否真正缺少无障碍提供器：Electron/Tauri/WebView2 内容区、Unity 场景视图、游戏、安装器部分页面常需要视觉回退。

`ControlType` 是角色，Pattern 才表示能力。定位时组合父容器、`AutomationId`、角色和名称；`Name` 可本地化或重名，`AutomationId` 也可能缺失。只有唯一命中才操作。`uia.ps1` 对重名窗口或重名控件会拒绝执行，要求补充条件，而不是静默取第一项或最大项。

`IsOffscreen` 不等于被遮挡；UIA 矩形中心也不保证可点。点击前仍需确认目标窗口在前台、控件启用且没有被覆盖层挡住。

## 2. 取图

```text
Screenshot{}
Snapshot{use_ui_tree:false, use_vision:true, display:[0]}       # 0.9.0：显式请求图像
Snapshot{use_ui_tree:true, use_dom:true, display:[0]}          # 需要浏览器 DOM 和元素 id 时
Snapshot{use_ui_tree:false, use_vision:true, region:[100,100,900,700]}
Snapshot{use_ui_tree:false, use_vision:true, save_path:"<TASK_TMP>/shot.png"}
```

本机 0.8.5 的 `Snapshot` 也支持 `use_vision`/`use_ui_tree`；要图像时显式设置 `use_vision:true`，或直接使用 `Screenshot`。0.9.0 还支持用 `region` 限定区域、用 `save_path` 落盘。只要画面时优先 `Screenshot`，它跳过 UI 树提取。

命令行图片落盘：

```powershell
node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs shot --out <TASK_TMP>/shot.png
```

拿到图后必须用 `read_image` 打开。若当前 Agent 提供原图读取工具，优先读取原始分辨率；只看工具文字摘要或缩略图不等于完成观察。

## 3. 坐标换算

0.9.0 的坐标契约是：图像可能缩小，而且图像左上角不一定是屏幕 `(0,0)`。

```text
screen_x = origin_x + image_x × (capture_width  / image_width)
screen_y = origin_y + image_y × (capture_height / image_height)
```

- `capture_width/height`：实际捕获区域的原图尺寸。
- `image_width/height`：模型看到的图像尺寸；若原图和显示图同尺寸，比例为 1。
- `origin_x/origin_y`：工具响应给出的“图像像素 `(0,0)` 对应的屏幕坐标”。
- `region` 截取时，原点是该区域左上角，不是显示器或虚拟桌面原点。
- 多显示器时先调用 `DisplayInventory{}`，使用 `bounds`/`work_area` 核对布局；副屏坐标可以为负。
- 如果响应没有给捕获原点，先不要猜。全屏主屏可以结合 `bounds` 判断；区域截取应重新获取区域原点，或用 UIA 的物理矩形交叉验证。

例：副屏捕获原点为 `(-1920, 0)`，图像是 960×540、实际捕获为 1920×1080，图中按钮位于 `(300,200)`，则屏幕坐标为 `(-1920 + 300×2, 0 + 200×2) = (-1320, 400)`。漏掉原点会点到主屏右侧完全不同的位置。

## 4. DPI 与缩放

- UIA 矩形是物理屏幕坐标；拿到后不要再乘一次系统缩放比例。
- 图像预览缩放要按两轴比例分别还原；裁剪 `crop.ps1` 时再加裁剪框偏移。
- 自写 UIA 客户端或定位线程应使用 DPI-aware API；Per-Monitor V2 还需处理 `WM_DPICHANGED`。
- `uia.ps1` 启动时调用 `SetProcessDPIAware()`，但不同 Windows 构建和远程会话仍可能改变有效 DPI。125%/150% 或混合 DPI 环境首次点击前先用截图核对。

## 5. 放大看细节

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/crop.ps1 `
  -In shot.png -Out zoom.png -X 900 -Y 300 -W 480 -H 260 -Scale 3
```

`X/Y/W/H` 是原图矩形。一次裁 300～600 px 见方，放大 2～3 倍适合检查小字、勾选状态、图标含义、错误提示和许可条款。需要空间参考线时，可在截图工具中设置 `width_reference_line`、`height_reference_line`。

## 6. 点击姿势

1. `uia.ps1 -Action focus -Title "<唯一窗口标题>"` 恢复并置前；脚本会复核前台 `HWND`，失败即停止。
2. `uia.ps1 -Action foreground` 再确认 PID 和标题。
3. 从 UIA 或截图得到目标坐标；UIA 元素禁用、离屏或重名时不操作，坐标必须落在目标窗口矩形内。
4. 点击：`Click{loc:[x,y], clicks:1}`。
5. 用 `WaitFor` 等待真实状态；条件等待失败时检查前台和焦点，不要直接重复点击。
6. 再次截图确认结果，再执行下一步。

## 7. 失败升级阶梯

1. UIA 元素找不到：滚动或展开后重查；仍没有则截图。
2. UIA 控件有唯一命中且有 Pattern：优先 Invoke/Toggle/SelectionItem/ExpandCollapse，而不是模拟坐标。
3. 坐标点不中：重新计算捕获原点、比例和 DPI，并检查遮挡；不要连续盲点。
4. 鼠标路径失败：尝试 Tab / Shift+Tab、Enter、Space、Alt 或应用快捷键；发送前后复核焦点。
5. 键盘也失败：改用软件 CLI 或配置文件，例如 ALCOM 的 VPM 层用 `vrc-get`。
6. 都不行：截图，把界面原样描述给用户，请用户处理后继续。

## 8. 反面教材

- 用 `App{mode:"launch", name:"Notepad"}` 未找到开始菜单项，随后 `resize{name:"Notepad"}` 命中用户自己最小化的记事本，坐标输入打到了前台窗口。结论：先创建唯一命名的测试窗口/文件；路径启动用 `launch_executable`；坐标动作前复核前台。
- 多屏副屏截图按钮坐标未加捕获原点，可能被映射到主屏另一位置。结论：任何截图点击都先确认原点、比例和显示器布局。
- 重名按钮静默取第一项可能修改错误字段。结论：重名就停止，补充父容器或让用户选择；界面变化后重新查询。
