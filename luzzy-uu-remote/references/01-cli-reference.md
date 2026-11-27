# 01 · uuyc-cli 命令参考

本文件以 **uuyc-cli 4.48.3.5946** 的本机 --help 输出与官方帮助中心为准。页面日期与冲突记录见
[05-sources.md](05-sources.md)。文中 DEVICE_ID 指 device list --json 返回的 data.items[].deviceId，不是设备名。

## 1. 定位与版本

Windows 默认不把 CLI 加入 PATH，也不保证固定安装目录。推荐顺序：

1. 环境变量 UUYC_CLI 指向 uuyc-cli.exe。
2. PATH 中的 uuyc-cli.exe / uuyc-cli。
3. 注册表 HKLM\SOFTWARE\Netease\GameViewerSetup 的 instDir 下的 bin\uuyc-cli.exe。
4. 常见安装目录（由 scripts/find-uuyc.ps1 自动探测）。

~~~powershell
# 读取注册表定位（官方写法）
$instDir = (Get-ItemProperty 'HKLM:\SOFTWARE\Netease\GameViewerSetup' -Name instDir).instDir
$cli = Join-Path $instDir 'bin\uuyc-cli.exe'
& $cli --version
~~~

版本要求：Windows 主控端 V4.43.0+；macOS 主控端 V4.45.0+；被控端 Windows/macOS，具体能力以命令返回为准。
适用场景：同账号远控与远程协助。

## 2. 顶层命令

| 命令 | 作用 | 常用子命令 |
|---|---|---|
| version | 显示 CLI 与主程序版本 | 无 |
| status | 应用诊断信息 | status --json |
| user | 当前登录用户信息 | user info、user wallet |
| device | 设备管理与连接 | list/ls、info、connect、disconnect、status |
| cloudpc | 云电脑管理 | list/ls、info、status、launch、shutdown、connect、disconnect |
| echo | 测试与主程序通信 | echo [message] |
| assist | 远程协助设置 | id、reset-code、set-code、allow、start、status |
| term | 远程终端会话（主控端管理被控设备） | new、attach、list/ls、has、rename、kill |
| lterm | 本机终端会话（被控端本机管理） | new、attach、list/ls、has、rename、kill |

通用规则：默认输出人类可读文本；支持 --json 的命令会输出结构化 JSON。成功写 stdout，错误写 stderr。

## 3. status / user / echo

### status --json

返回字段包含 appVersion、osVersion、isLoggedIn、serviceStatus、networkStatus、lastError。

~~~powershell
uuyc-cli status --json
~~~

判断可用性至少要同时看 serviceStatus=running、networkStatus=connected、isLoggedIn=true。lastError 非空时先排查。

### user info / user wallet

~~~powershell
uuyc-cli user info --json
uuyc-cli user wallet --json
~~~

user info 用于确认当前登录账号；wallet 查询钱包余额与积分。均以实际返回字段为准。

### echo

~~~powershell
uuyc-cli echo
uuyc-cli echo "hello" --json
~~~

echo 成功表示 CLI 能同主应用通信。--version 不要求主应用运行；大多数查询和控制命令需要主应用保持运行，部分命令需要登录。

## 4. device 设备管理

| 命令 | 作用 |
|---|---|
| uuyc-cli device list --json（别名 ls） | 查询可连接设备列表，data.items[] 含 deviceId、deviceName、platform、isOnline |
| uuyc-cli device info DEVICE_ID --json | 查询设备详情 |
| uuyc-cli device connect DEVICE_ID --json | 发起远控（异步提交） |
| uuyc-cli device status --json | 查询连接状态，data.connections[] 含 connectionState、lastError |
| uuyc-cli device disconnect DEVICE_ID --json | 断开指定设备；省略 ID 会断开全部普通设备连接 |

device connect 是异步命令。返回成功只代表请求已提交，必须继续查询 device status：

- connecting：正在连接。
- connected：已连接。
- failed：连接失败，结合 lastError 排查。

设备名称只用于展示，不能替代 DEVICE_ID。device disconnect 省略 ID 的影响范围很大，执行前必须确认。

## 5. cloudpc 云电脑

| 命令 | 作用 |
|---|---|
| uuyc-cli cloudpc list --json（别名 ls） | 查询云电脑列表 |
| uuyc-cli cloudpc info CLOUD_PC_ID --json | 查询云电脑详情（含 powerState） |
| uuyc-cli cloudpc status --json | 查询云电脑远控连接状态（不显示开关机进展） |
| uuyc-cli cloudpc launch CLOUD_PC_ID --json | 开机（异步） |
| uuyc-cli cloudpc shutdown CLOUD_PC_ID --json | 关机；必须指定 ID |
| uuyc-cli cloudpc connect CLOUD_PC_ID --json | 连接云电脑；必须先开机 |
| uuyc-cli cloudpc disconnect CLOUD_PC_ID --json | 断开云电脑连接；省略 ID 断开全部云电脑连接 |

异步链路：launch 后轮询 cloudpc info，直到 powerState=running，再 cloudpc connect。
cloudpc shutdown 必须带 ID，不会因为省略 ID 而执行全部关机。

## 6. term 远程终端（主控端 → 被控设备）

### 6.1 语法

~~~text
uuyc-cli term [OPTIONS] [SUBCOMMAND]
  -d, --device id    Target device ID
  new [name]         Create and attach a new terminal session
  attach [name]      Attach to an existing terminal session
  ls, list           List terminal sessions
  has NAME           Check whether a terminal session exists
  rename OLD NEW     Rename a terminal session
  kill NAME          Terminate a terminal session
~~~

term 的每条命令都要带 -d DEVICE_ID，且 -d 要放在子命令之前：

~~~powershell
uuyc-cli term -d DEVICE_ID new SESSION_NAME
uuyc-cli term -d DEVICE_ID attach SESSION_NAME
uuyc-cli term -d DEVICE_ID list --json
uuyc-cli term -d DEVICE_ID has SESSION_NAME --json
uuyc-cli term -d DEVICE_ID rename OLD_NAME NEW_NAME --json
uuyc-cli term -d DEVICE_ID kill SESSION_NAME --json
~~~

### 6.2 term new / attach

- term new [name] [--shell powershell|cmd|zsh|bash]：创建并接管新会话；不写 name 时自动生成。
- term attach [name]：接管已有会话；不写 name 时尝试接管唯一会话。
- Windows 端 new/attach 会接管当前交互式终端，不支持 --json；macOS 端会调起主控端窗口，不支持 --json。
- Windows 端可用 --shell powershell 或 --shell cmd；macOS 端可用 --shell zsh 或 --shell bash。
- 被控端要求解锁时，即使加 --json 也可能需要输入密码。

### 6.3 term list / has / rename / kill

- list --json 返回 data.items[]，字段含 name、deviceId、deviceName、shell、state、createdAt。
- has NAME --json 判断会话是否存在且可接入：退出码 0=存在且可用，1=不存在；不要只看 JSON 顶层 success。
- rename OLD NEW --json 重命名会话；新名字不能已被占用。
- kill NAME --json 结束会话；会话及历史输出不可恢复。

## 7. lterm 本机终端（被控端本机管理）

### 7.1 语法

~~~text
uuyc-cli lterm [OPTIONS] [SUBCOMMAND]
  new [name]         Create and attach a new terminal session
  attach [name]      Attach to an existing terminal session
  ls, list           List terminal sessions
  has NAME           Check whether a terminal session can be attached
  rename OLD NEW     Rename a terminal session
  kill NAME          Terminate a terminal session
~~~

lterm 不需要设备 ID，管理的是“本机由 UU远程创建的终端会话”，不会扫描或接管其他终端软件创建的会话。

~~~powershell
uuyc-cli lterm new SESSION_NAME --shell powershell
uuyc-cli lterm attach SESSION_NAME
uuyc-cli lterm list --json
uuyc-cli lterm has SESSION_NAME --json
uuyc-cli lterm rename OLD_NAME NEW_NAME --json
uuyc-cli lterm kill SESSION_NAME --json
~~~

本地实测补充：

- Windows 下 lterm new/attach 同样要求交互式 TTY；管道 stdin 会报 require an interactive terminal。
- Windows 下 lterm 的 --shell 只接受 powershell 或 cmd；官方旧教程里的完整路径写法在当前 4.48.3 上不适用，按 --help 为准。
- lterm has 的退出码语义与 term has 相同：0=存在且可接入，1=不存在。

## 8. assist 远程协助

| 命令 | 作用 |
|---|---|
| uuyc-cli assist id --json | 获取本机协助 ID |
| uuyc-cli assist reset-code --json | 刷新临时验证码 |
| uuyc-cli assist set-code CODE --json | 设置自定义验证码 |
| uuyc-cli assist set-code --code-stdin --json | 从标准输入读取验证码（推荐，避免进入命令历史） |
| uuyc-cli assist allow on --json | 开启允许他人远程协助本机 |
| uuyc-cli assist allow off --json | 关闭允许他人远程协助本机 |
| uuyc-cli assist start ASSIST_ID CODE --json | 向其他设备发起远程协助 |
| uuyc-cli assist status ASSIST_ID --json | 查询远程协助进展 |

assist start 提交成功不代表已接管，必须继续查询 assist status。协助设置在本机不要求登录，向其他设备发起协助需要登录。

## 9. 输出格式与退出码

| 退出码 | 含义 |
|---|---|
| 0 | 操作成功；term/lterm has 表示目标存在且可用 |
| 1 | term/lterm has 判断为否，不代表服务异常 |
| 2 | 命令或参数用法错误 |
| 101 | 尚未登录 |
| 102 | 无法连接主应用或终端服务 |
| 104 | 参数无效、缺失，或会话名已被占用 |
| 105 | 查询超时、响应不可用或解析失败（常见于被控端限流） |
| 106 | 设备或终端会话不存在 |
| 108 | 当前环境无法接管终端 |
| 110 | 普通设备离线 |
| 118 / 119 | 远程协助验证超时或失败 |

判断异步命令是否完成，不要只看提交是否成功，应继续查询对应 status/info。

## 10. 与旧版 CLI 的差异

官方 2026-06-25 的 CLI 博客仍描述旧一代语法：term <设备名>、--device-id、--list-sessions、--new-session、--session-id、--kill-session，以及旧退出码 0/1/2/3/4/5/6/99。该语法与当前 4.48.3 的 --help 完全不一致，**不要按旧博客操作**。以本文件、help/cli.html 和 uuyc-cli --help 为准。

## 11. 相关文件

- 终端功能与会话生命周期：[02-terminal-feature.md](02-terminal-feature.md)
- 驱动实现：[03-driver-internals.md](03-driver-internals.md)
- 实测故障：[04-troubleshooting.md](04-troubleshooting.md)
- 来源与版本：[05-sources.md](05-sources.md)
