---
name: luzzy-uu-remote
description: >
  网易 UU远程（UU Remote / GameViewer）CLI 与终端（term/lterm）控制技能：从本机查询设备、发起远控、
  在另一台电脑远程执行 PowerShell 命令、创建/接管/列出/重命名/结束终端会话，以及管理云电脑与远程协助。
  触发词：UU远程、UU远程 CLI、uuyc-cli、term、lterm、远程终端、远程执行命令、远程 PowerShell、远程跑脚本、
  控制我的另一台电脑、查看在线设备、结束终端会话、UU远程命令、UU远程终端。
  也适用于：脚本里调用 term/lterm 报 require an interactive terminal、被控端输出中文乱码、
  Connect device failed 105 操作过于频繁、has 返回 success 但退出码为 1、终端会话断线重连。
  不用于：图形桌面鼠标键盘操作（用 computer-use 技能或 UU远程图形远控）、ToDesk/向日葵/RDP/SSH 等非 UU远程工具、
  被控端未安装或未登录 UU远程的设备、Linux 或移动端作为被控端（官方不支持）。
license: MIT（本技能原创内容）；references/upstream/ 下官方文档版权归网易所有，仅作离线存档与引用
metadata:
  name: luzzy-uu-remote
  version: "1.0.0"
  created: "2026-11-24"
  basis: "UU远程官方帮助中心 + uuyc-cli 4.48.3.5946 实机验证"
  verification: "Windows 主控端本机 lterm 与 Windows 被控端 term 双向实测通过；macOS 主控/被控端未实测（NOT_RUN）"
---

# luzzy-uu-remote · UU远程 CLI 与终端控制

用 UU远程的 uuyc-cli 在另一台电脑上执行命令。核心是一条命令：

~~~powershell
python scripts/uu-remote.py DEVICE_ID SESSION_NAME "要执行的 PowerShell 命令" 120
~~~

它解决三件事：term/lterm 必须交互式 TTY、被控端 GBK 中文乱码、命令结束标记与退出码回收。
直接调 CLI 的完整命令表见 [references/01-cli-reference.md](references/01-cli-reference.md)；
驱动原理与改造方法见 [references/03-driver-internals.md](references/03-driver-internals.md)。

## 前置条件

| 依赖 | 必需 | 说明 |
|---|---|---|
| Windows 主控端 UU远程 V4.43.0+ | 是 | 本驱动仅支持 Windows 主控端；官方 CLI 另支持 macOS 主控端 V4.45.0+，但未实测 |
| 被控端 UU远程并已登录同一账号 | 是 | 被控端支持 Windows/macOS；设备必须在线 |
| Python 3.10+ | 是（仅驱动脚本） | 脚本使用现代类型标注；3.9 及以下会语法报错 |
| pywinpty | 是（仅驱动脚本） | 安装：python -m pip install pywinpty；只支持 Windows |
| PowerShell 5.1+ | 是（被控端默认 Shell） | 也可在新建会话时指定 --shell cmd |
| UU远程客户端主程序保持运行 | 是 | 大多数查询与控制命令需要主程序；仅 --version 不需要 |

## 30 秒自检

在技能目录下打开 PowerShell：

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/find-uuyc.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uu-status.ps1
~~~

预期：第一行输出 uuyc-cli.exe 的完整路径；随后看到 version、echo、status --json、device list --json 的结果。
找不到 CLI 时，先确认 UU远程已安装并启动，或设置环境变量 UUYC_CLI 指向 uuyc-cli.exe。

## 三个入口怎么选

| 场景 | 用什么 | 说明 |
|---|---|---|
| 临时手工敲一条命令、需要交互式操作 | 直接 uuyc-cli term/lterm | 必须在真实终端窗口里运行，term new/attach 不支持 --json |
| 脚本或 Agent 批量执行、需要拿回输出和退出码 | scripts/uu-remote.py | 内部用 ConPTY 伪终端，自动 new 或 attach |
| 只想查询、不进入终端 | term/lterm ls、has，device list/status | 可用 --json，适合脚本解析 |
| 图形桌面操作 | computer-use 技能或 UU远程图形远控 | 本技能只覆盖命令行，不做鼠标键盘 |

## 核心概念：term 与 lterm

| 命令族 | 作用位置 | 设备参数 | 典型用途 |
|---|---|---|---|
| term | 主控端管理远程设备的终端会话 | 每条命令都要 -d DEVICE_ID | 在另一台电脑上执行命令 |
| lterm | 被控端本机管理自己的终端会话 | 不需要设备 ID | 在被控电脑上管理 UU远程创建的会话 |

会话生命周期要点：

- term new 创建并接管新会话；term attach 接管已有会话。lterm 同理。
- 关闭主控端终端窗口或退出页面只断开连接，不终止会话；可重新 attach。
- 手动 kill 会话、在被控端执行 exit、或被控端程序重启后，会话及历史输出无法恢复。
- 同一被控设备可以同时存在多个终端会话；会话名在同一设备内唯一。
- 同一会话不要并发 attach 两个驱动实例，会互相抢输入；需要并行时用不同会话名。

## 远程执行：scripts/uu-remote.py

### 用法

~~~powershell
python scripts/uu-remote.py DEVICE_ID SESSION_NAME "PowerShell 命令" [超时秒数]
python scripts/uu-remote.py local SESSION_NAME "PowerShell 命令" [超时秒数]
~~~

- DEVICE_ID：device list --json 里 data.items[].deviceId，不是设备名。
- SESSION_NAME：不存在则自动 new，存在则自动 attach；建议每个任务固定一个会话名，便于复用。
- local：走 lterm，在本机验证驱动或管理本机会话时使用。
- 超时秒数：默认 120；长任务按需加大，驱动只负责等待，不会主动杀远端进程。

### 示例

~~~powershell
# 查看主机名与当前用户
python scripts/uu-remote.py DEVICE_ID ops "hostname; whoami"

# 查看目录、系统版本、内存
python scripts/uu-remote.py DEVICE_ID ops "Get-ChildItem $env:USERPROFILE | Select-Object -First 5; Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version"

# 运行多行脚本并捕获退出码
python scripts/uu-remote.py DEVICE_ID build "Set-Location $env:TEMP; Write-Output 'start'; cmd /c exit 3"
~~~

### 输出约定

stdout 是远端命令的原始输出（已按 UTF-8 解码），最后一行固定为：

~~~text
__EXIT__:<远端退出码>
~~~

驱动自身的退出码表示“是否成功拿到结果”，不代表远端命令成功：

| 驱动退出码 | 含义 | 处理 |
|---|---|---|
| 0 | 已捕获输出与 __EXIT__ | 再检查 __EXIT__ 的数值 |
| 3 | 没看到终端提示符 | 检查被控端是否锁屏、CLI 是否卡住 |
| 4 | 没捕获到结束标记 | 查看 stderr 中的输出尾部；常见是命令把 Shell 卡住或超时太短 |
| 5 | has 查询失败 | 通常是 105 限流或 102 服务不可用 |
| 6 | 缺少 pywinpty | 执行 python -m pip install pywinpty |

PowerShell 命令里如果包含双引号，注意外层引号：在 PowerShell 中用单引号包裹整个命令；在 Bash 中同样用单引号，避免 $ 变量被本地展开。

## 常用命令速查

| 目的 | 命令 |
|---|---|
| 查看设备列表 | uuyc-cli device list --json |
| 查看设备连接状态 | uuyc-cli device status --json |
| 发起远控（异步） | uuyc-cli device connect DEVICE_ID --json |
| 列出远程终端会话 | uuyc-cli term -d DEVICE_ID list --json |
| 判断远程会话是否存在 | uuyc-cli term -d DEVICE_ID has SESSION_NAME --json |
| 新建远程终端会话 | uuyc-cli term -d DEVICE_ID new SESSION_NAME --shell powershell |
| 接管远程终端会话 | uuyc-cli term -d DEVICE_ID attach SESSION_NAME |
| 重命名远程会话 | uuyc-cli term -d DEVICE_ID rename OLD NEW --json |
| 结束远程会话 | uuyc-cli term -d DEVICE_ID kill SESSION_NAME --json |
| 列出本机会话 | uuyc-cli lterm list --json |
| 判断本机会话 | uuyc-cli lterm has SESSION_NAME --json |
| 结束本机会话 | uuyc-cli lterm kill SESSION_NAME --json |
| 云电脑列表 | uuyc-cli cloudpc list --json |
| 云电脑开机（异步） | uuyc-cli cloudpc launch CLOUD_PC_ID --json |
| 远程协助 ID | uuyc-cli assist id --json |

完整参数、云电脑、远程协助与退出码见 [references/01-cli-reference.md](references/01-cli-reference.md)。

## 关键约束与红线

1. 仅同账号远控：term/lterm 只在同一 UU远程账号的设备之间可用；远程协助不支持终端。
2. 必须能在真实终端里交互：term new/attach 与 lterm new/attach 会接管当前终端，管道 stdin 会报 require an interactive terminal；脚本必须用 uu-remote.py 的 ConPTY 方案。
3. 锁屏验证不能代输密码：被控端锁屏时，终端会要求系统账户密码；驱动只检测到密码提示就退出，不保存、不代填密码。请用户先在 UU远程客户端验证或解锁。
4. has 不能只看 success：lterm has 在会话不存在时返回 success: true、exists: false，但进程退出码为 1；判断存在性必须读退出码（0=存在，1=不存在）。
5. 105 是限流不是故障：短时间内重复建连或 has 会返回 105 操作过于频繁；等 20–60 秒并降低重试频率，驱动默认重试 4 次、每次间隔 12 秒。
6. 中文乱码要在被控端转码：被控端代码页常是 GBK；驱动已在远端把输出转 UTF-8 再 Base64 回传。直接读 PTY 原始输出会乱码。
7. 结束标记用拼接构造：如果命令回显里出现完整 marker，会被误判为结束；驱动用字符串拼接生成 marker，避免回显命中。
8. 破坏性命令先确认：远程命令以被控端登录用户权限运行，删除、关机、改配置、批量脚本必须先向用户确认目标设备与范围。
9. 不要绕过认证：不得用本技能尝试绕过 UU远程登录、锁屏验证或设备授权；只操作已授权的设备。
10. 官方旧文档可能过时：2026-06-25 的 CLI 博客描述的是旧一代参数，和当前 CLI 4.48.3 冲突；以 help/cli.html 与本机 --help 为准，见 [references/05-sources.md](references/05-sources.md)。

## 故障排查（先看这里）

| 症状 | 最可能原因 | 处理 |
|---|---|---|
| Error: lterm new and attach require an interactive terminal | 用管道或脚本直接调 CLI | 改用 scripts/uu-remote.py，或打开真实终端窗口 |
| Connect device failed: 操作过于频繁，请稍后再试（105） | 被控端限流 | 等 20–60 秒，降低重试频率；驱动已内置重试 |
| has 返回 success 但实际不存在 | 只看 JSON 顶层 success | 改看进程退出码：0 存在，1 不存在 |
| 输出中文乱码 | 被控端代码页为 GBK | 用驱动；或远端先 chcp 65001 并统一编码 |
| terminal session name already exists | new 了已存在的名字 | 改用 attach，或换会话名 |
| 提示 password / 密码 | 被控端锁屏 | 让用户先在客户端完成验证；不要代输密码 |
| 当前环境无法接管终端（108） | 当前进程不是交互式终端 | 用驱动或在真实终端窗口运行 |
| 设备离线（110） | 被控端未上线 | 让用户启动被控端 UU远程并确认在线 |
| 找不到 uuyc-cli.exe | Windows 默认不加 PATH | 运行 scripts/find-uuyc.ps1 或设置 UUYC_CLI |
| 命令一直不返回 | 远端命令等待输入或死循环 | 驱动超时后返回 4；用任务管理器或新会话处理，谨慎 kill |

更多带原因分析和修复命令的排查见 [references/04-troubleshooting.md](references/04-troubleshooting.md)。

## 文件地图

| 文件 | 内容 |
|---|---|
| SKILL.md | 本文件：触发条件、前置条件、入口选择、核心约束 |
| README.md | 人类可读的安装与快速开始 |
| scripts/uu-remote.py | 远程执行驱动（ConPTY + Base64 + marker） |
| scripts/find-uuyc.ps1 | 自动探测 uuyc-cli.exe 路径 |
| scripts/uu-status.ps1 | 一键输出 version、echo、status、device list |
| references/01-cli-reference.md | 完整 CLI 命令参考与退出码 |
| references/02-terminal-feature.md | 终端功能、会话生命周期、锁屏与多会话 |
| references/03-driver-internals.md | 驱动原理、协议、二次开发与安全边界 |
| references/04-troubleshooting.md | 实测故障、根因与修复 |
| references/05-sources.md | 官方来源、抓取日期、版本与冲突裁决 |
| references/06-verification.md | 本机实测记录与未验证项（NOT_RUN） |
| references/upstream/ | 官方文档原文离线存档（只读） |

## 来源与置信度（摘要）

- 当前权威：官方帮助中心《UU远程 CLI 怎么用？》 https://uuyc.163.com/help/cli.html（页面日期 2026-06-05）。
- 终端功能：官方《UU远程终端怎么用？》 https://uuyc.163.com/help/20260509/40220_1299599.html（页面日期 2025-01-18）。
- 本机实测：uuyc-cli 4.48.3.5946，Windows 主控端 + Windows 被控端；详见 [references/06-verification.md](references/06-verification.md)。
- 已知冲突：2026-05-19 官方博客 FAQ 说终端每次仅支持一个会话，但官方终端教程与实测 CLI 均支持多会话；本技能按“官方教程 + 实测”优先，并在 [references/05-sources.md](references/05-sources.md) 保留冲突记录。
- 未验证：macOS 主控端/被控端、Linux 被控端（官方明确不支持）、Android/iOS 主控端，均为 NOT_RUN。
