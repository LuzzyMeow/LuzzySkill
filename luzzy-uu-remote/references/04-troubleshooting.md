# 04 · 故障排查

本文件按“现象 → 根因 → 处理”组织，均来自本机实测或官方退出码定义。命令中的 DEVICE_ID、
SESSION_NAME 需要替换为实际值。

## 1. 快速定位顺序

1. 运行 scripts/uu-status.ps1，确认 CLI 存在、服务运行、已登录、设备在线。
2. 用 uuyc-cli term -d DEVICE_ID list --json 或 lterm list --json 查看会话状态。
3. 用 uuyc-cli term -d DEVICE_ID has SESSION_NAME --json 判断会话是否存在（看退出码）。
4. 再运行 scripts/uu-remote.py 执行最小只读命令（hostname 或 whoami）验证链路。
5. 最后才执行变更类命令。

## 2. 常见故障表

| 现象 | 可能根因 | 处理 |
|---|---|---|
| 提示 "new and attach require an interactive terminal" | 用管道/重定向调用 term new/attach，CLI 要求交互式 TTY | 改用 scripts/uu-remote.py；不要直接 echo 命令管道给 term new |
| term new 退出码 0 但没有会话 | 同上，CLI 拒绝交互式调用但退出码仍为 0 | 用 uuyc-cli term -d DEVICE_ID list --json 核实；改用 pywinpty 驱动 |
| has 返回 success:true 但没有会话 | 只看 JSON 顶层 success 是错误用法；has 的结论在退出码 | 退出码 0=存在，1=不存在；脚本已按退出码判断 |
| 返回 105 或“操作过于频繁，请稍后再试” | 被控端限流，短时间重复建连 | 等 20–60 秒再试；批量任务加间隔；脚本对 has 重试 4 次×12 秒 |
| 返回 102 | 无法连接主应用或终端服务 | 确认 UU远程主程序已启动、服务运行、未被安全软件拦截 |
| 返回 104 | 参数无效、缺失，或会话名已被占用 | 检查设备 ID、会话名；换一个未被占用的会话名 |
| 返回 106 | 设备或终端会话不存在 | 重新 list 获取准确 ID 与会话名；确认设备未被删除 |
| 返回 108 | 当前环境无法接管终端 | 多见于非交互式环境或平台限制；改用本机桌面会话或检查版本 |
| 返回 110 | 设备离线 | 确认被控端开机、UU远程运行、网络正常 |
| 返回 118/119 | 远程协助验证超时或失败 | 检查协助 ID、验证码、两端登录状态与网络 |
| 远程输出中文乱码 | 被控端代码页为 GBK，本地按 UTF-8 解码 | 使用 uu-remote.py 的 Base64 链路；不要直接读原始 ConPTY 输出 |
| 命令只回显、不执行 | 提示符尚未出现就发送了命令 | 使用当前驱动等待提示符；不要用固定 sleep 1–2 秒 |
| 命令已执行但脚本报“未捕获到结束标记” | marker 被回显干扰、输出过大、远端会话异常 | 用随机 token marker；简化命令；检查远端是否仍在运行 |
| 新建会话时提示需要密码 | 被控端锁屏，终端要求系统账户验证 | 在 UU远程客户端完成验证或解锁被控端；验证只验身份不解锁屏幕 |
| Python 报 ModuleNotFoundError: winpty | 未安装 pywinpty | python -m pip install pywinpty |
| 找不到 uuyc-cli.exe | CLI 未安装、未启动或不在 PATH | 用 scripts/find-uuyc.ps1 定位；设置 UUYC_CLI 环境变量 |
| 脚本执行 PowerShell 报“字符串缺少终止符” | .ps1 保存为无 BOM UTF-8，Windows PowerShell 5.1 按 GBK 解析中文 | 脚本只用 ASCII 字符；或保存为 UTF-8 with BOM |

## 3. 典型排查命令

### 3.1 检查 CLI 与服务

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uu-status.ps1
~~~

期望看到 version、echo: hello、status 的 isLoggedIn=true、device list 中目标设备 isOnline=true。

### 3.2 检查会话

~~~powershell
uuyc-cli term -d DEVICE_ID list --json
uuyc-cli term -d DEVICE_ID has SESSION_NAME --json
echo $LASTEXITCODE
~~~

has 的关键是退出码：0=存在，1=不存在。若返回 105，等待后重试。

### 3.3 最小链路测试

~~~powershell
python scripts/uu-remote.py DEVICE_ID smoke_test "hostname; whoami; Get-Date"
~~~

预期输出包含被控端主机名、用户名、时间，并以 __EXIT__:0 结束。若失败，按驱动退出码 3/4/5/6 排查。

### 3.4 清理会话

~~~powershell
uuyc-cli term -d DEVICE_ID kill SESSION_NAME --json
uuyc-cli lterm kill SESSION_NAME --json
~~~

kill 会终止远端进程，执行前确认会话中没有仍在运行的重要任务。

## 4. 平台相关

### Windows 主控端

- term new/attach 会接管当前交互式终端，不支持 --json；不要在脚本里期望 JSON。
- 主控端对被控 Windows 的锁屏自动验证不生效，需要手动输入密码。
- PowerShell 脚本文件建议 ASCII-only，避免代码页问题。

### macOS 主控端

- term new/attach 会调起主控端窗口，不支持 --json。
- 被控 macOS 未登录时无法在终端页面登录，需要先用图形远控登录。
- macOS 被控不会自动打开终端窗口，需在本机 lterm attach。

### 移动端主控

- 移动端可用系统输入法、语音输入；退出时区分“退出远控”和“退出并终止进程”。

### Linux 被控端

- 官方明确暂不支持作为被控端；不要尝试用 term 连接 Linux 设备。

## 5. 错误码与业务判断的边界

CLI 退出码 0 只表示命令本身成功，不代表远端命令成功。远端命令的退出码要看驱动输出末尾的 __EXIT__。
例如远端执行 exit 7，驱动本地退出码仍可能是 0，但 __EXIT__:7 表示命令失败。

同理，device connect、cloudpc launch 等异步命令返回 0 只代表请求已提交，必须继续查询 status/info，
不能把“提交成功”当成“连接成功”或“开机完成”。

## 6. 相关文件

- CLI 命令：[01-cli-reference.md](01-cli-reference.md)
- 终端功能：[02-terminal-feature.md](02-terminal-feature.md)
- 驱动实现：[03-driver-internals.md](03-driver-internals.md)
