# Windows-MCP 工具参考

本页参数以本机 **Windows-MCP 0.8.5 / 20 个工具**的 `tools/list` 实测 schema 为准。官方 **0.9.0 / 21 个工具**的差异单列在文末；不要把本机缺少的参数直接传给旧版。

调用方式二选一：

- DSH 接入后使用 `mcp__windows__*` 工具组。
- 命令行：`node <TOOL_ROOT>/.skills/luzzy-windows-mcp/scripts/wmcp.mjs call <ToolName> --args-file <TASK_TMP>/args.json`。

PowerShell 5.1 向原生进程传递内联 JSON 可能吞掉双引号，参数较多或包含中文时优先使用 `--args-file`。先用 `wmcp.mjs schema <Tool>` 查询当前安装版本的完整 schema。

## 观察与等待

| 工具 | 必填 | 本地关键参数 | 说明与实测 |
| --- | --- | --- | --- |
| `Snapshot` | 无 | `use_vision=false`、`use_dom=false`、`use_annotation=true`、`use_ui_tree=true`、`display`、`width_reference_line`、`height_reference_line` | `display` 必须是索引数组，如 `[0]`。本机 0.8.5 全桌面 UIA 遍历约 250 秒；只要画面时优先 `Screenshot`，要元素 id 时才遍历树 |
| `Screenshot` | 无 | `use_annotation=false`、`width_reference_line`、`height_reference_line`、`display` | 截图优先返回图片块和光标/显示器信息；拿到图片后必须用 `read_image` 真正查看 |
| `DisplayInventory` | 无 | 无 | 返回 `index`、`device`、`primary`、`bounds`、`work_area`、`resolution`、`orientation`、`effective_dpi`、`scale` |
| `WaitFor` | `condition` | `text`、`window_name`、`timeout=10`、`interval=0.25`、`use_dom=false` | 条件包括 `text_exists`、`active_window`、`element_exists`、`element_enabled`、`focused_element`。本机 0.8.5 的 `active_window`/`focused_element` 曾恒为空，前台窗口改用 `uia.ps1 -Action foreground` |
| `Scrape` | `url` | `query`、`use_dom=false`、`use_sampling=true` | `use_dom:true` 要求受支持浏览器先打开该 URL。本机 0.8.5 曾返回 `No DOM information found`；读网页正文优先 anysearch extract |

## 输入与窗口

| 工具 | 必填 | 本地关键参数 | 说明与实测 |
| --- | --- | --- | --- |
| `Click` | 无，但必须提供 `loc` 或 `label` | `loc:[x,y]`、`label:int`、`button="left"`、`clicks=1` | `clicks=0` 悬停、1 单击、2 双击。坐标点击不识别窗口，点击前复核前台 |
| `Type` | `text` | `loc`、`label`、`clear=false`、`caret_position="idle"`、`press_enter=false` | `caret_position` 为 `start`/`idle`/`end`。中文或长文本可先写剪贴板再 Ctrl+V，但需先评估覆盖用户剪贴板的影响 |
| `Shortcut` | `shortcut` | `"ctrl+s"`、`"alt+tab"`、`"win"`、`"ctrl+shift+esc"` 等 | 组合键用 `+` 连接；发送前后复核焦点 |
| `Scroll` | 无 | `loc`、`label`、`type="vertical"`、`direction="down"`、`wheel_times=1` | `type` 为 `vertical`/`horizontal`；`direction` 为 `up`/`down`/`left`/`right`。1 wheel 约 3～5 行 |
| `Move` | 无，但通常提供 `loc` | `loc`、`label`、`drag=false`、`from_loc`、`duration` | 拖拽时给 `from_loc` 可明确起点；拖拽是合成输入，部分 XAML shell 表面不响应 |
| `MultiSelect` | 无 | `locs`、`labels`、`press_ctrl=true` | 批量选择。0.8.5 的 schema 接受数组；0.9.0 也接受 JSON 字符串 |
| `MultiEdit` | 无 | `locs`、`labels` | 批量填写；文本必须是字符串 |
| `App` | 无 | `mode="launch"`、`name`、`window_loc`、`window_size`、`executable`、`args`、`cwd` | 四模式：`launch`、`launch_executable`、`resize`、`switch`。`launch` 只查开始菜单名；路径启动用 `launch_executable` 和绝对路径。本机 0.8.5 实测 `args` 可为字符串或数组 |

## 系统与文件

| 工具 | 必填 | 本地关键参数 | 说明与实测 |
| --- | --- | --- | --- |
| `PowerShell` | `command` | `timeout=30` | 在 Windows-MCP 进程环境执行命令。驱动 UIA 更推荐直接运行 `uia.ps1`；命令结果可能含 CLIXML 包装 |
| `FileSystem` | `mode`、`path` | `destination`、`content`、`pattern`、`recursive=false`、`append=false`、`overwrite=false`、`offset`、`limit`、`encoding="utf-8"`、`show_hidden=false` | 八模式：`read`、`write`、`copy`、`move`、`delete`、`list`、`search`、`info`。相对路径通常以桌面为基准；工作区文件使用绝对路径并先确认最终路径 |
| `Clipboard` | `mode` | `text` | `mode=get/set`。读取会接触隐私，写入会覆盖用户剪贴板；密码和验证码不要经过剪贴板 |
| `Process` | `mode` | `name`、`pid`、`sort_by="memory"`、`limit=20`、`force=false` | `mode=list/kill`；`sort_by` 为 `memory`/`cpu`/`name`。**没有 `filter_name`**，传了会触发 schema 校验错误 |
| `Notification` | `title`、`message`、`app_id` | 无其它必填 | Windows toast 通知，`app_id` 是必需的 AppUserModelID；不要频繁打扰用户 |
| `Registry` | `mode`、`path` | `name`、`value`、`type="String"` | 四模式：`get`、`set`、`delete`、`list`。`get` 的 `name` 必填，默认值写 `"(default)"`；写操作先确认键、值名、数据类型和 32/64 位视图 |
| `Wait` | `duration` | 整数秒 | 仅在无法用 `WaitFor` 做条件等待时使用；优先等待真实状态，而不是固定睡眠 |

## 返回形状

MCP 工具返回 `content[]`：文本块包含结果摘要，截图类工具还返回图片块。`wmcp.mjs` 会把图片块 base64 解码后写入 PNG，并打印路径。图片路径不是“已经看过”的证明，Agent 仍需打开图像检查。

## 0.9.0 相对 0.8.5 的差异

| 区域 | 本机 0.8.5 | 官方 0.9.0 |
| --- | --- | --- |
| 工具数量 | 20 | 21，新增 `ControlStatus(release:false)` |
| 桌面控制 | 无本技能记录的门控 | 默认 `relaxed`；直接输入和 `App switch/resize` 需要桌面所有权 |
| `Snapshot` | `display`；本机曾出现长遍历 | 增加 `region`、`save_path`；要图像需 `use_vision:true` 或 `save_path` |
| `Screenshot` | `display`、标注、参考线 | 增加 `region`、`save_path`；默认跳过 UI 树 |
| 图像坐标 | 旧视觉说明只乘比例 | 必须再加捕获原点；图像 `(0,0)` 不一定是屏幕 `(0,0)` |
| `Type{clear:true}` | 旧实现可能使用 Ctrl+A | 使用 Home、Shift+End、Backspace；报告失焦和可读回结果 |
| `PowerShell` | `command`、`timeout` | 增加 `max_output=20000`，0 表示不截断 |
| 窗口遍历 | 本机环境曾等待无响应窗口约 250 秒 | 跳过遍历期间关闭或无响应的窗口；可用 `WINDOWS_MCP_EXCLUDE_PROCESSES` 排除 |
| 远程服务 | 按安装版本配置 | 认证、IP 白名单、TLS、工具白名单选项已系统化 |

0.9.0 的图像硬上限为 1920×1080；`region` 的格式是虚拟桌面坐标 `[left,top,right,bottom]`，优先于 `display`，越界会报错。

## 本机 0.8.5 的已知行为边界

- `wmcp check` 的 `serverInfo.version: 4.1.6` 是 FastMCP 框架版本；包版本是 0.8.5。
- 本机唯一显示器实测为 2560×1440、96 DPI、scale 1.0；这只是环境快照，不要把参数写死。
- `Snapshot{use_ui_tree:true}` 的全桌面遍历曾在当前机器上约 250 秒；其它机器或 0.9.0 可能不同。
- `Scrape{use_dom:true}` 在本机曾要求先在受支持浏览器打开 URL；它不是通用的网页正文读取工具。
- 0.9.0 的安装和端到端 GUI 行为未在本机执行；**NOT_RUN**。
