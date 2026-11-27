# luzzy-uu-remote

通过网易 UU远程的 uuyc-cli 与终端功能，从本机直接控制另一台电脑：远程执行 PowerShell 命令、管理 term/lterm 会话、查询设备和云电脑。

## 适合谁

- 需要在另一台 Windows 电脑上跑命令、查日志、部署程序（本驱动仅支持 Windows 主控端）。
- 已经安装 UU远程，且两台设备登录同一个账号。
- 想让脚本或 Agent 自动执行远程命令，而不是手工点图形界面。

## 前置条件

| 依赖 | 必需 | 说明 |
|---|---|---|
| Windows 主控端 UU远程 V4.43.0+ | 是 | 本驱动仅支持 Windows 主控端；官方 CLI 另支持 macOS 主控端 V4.45.0+，但未实测 |
| 被控端 UU远程并已登录同一账号 | 是 | 被控端支持 Windows/macOS；设备必须在线 |
| Python 3.10+ | 是（仅驱动脚本） | 脚本使用现代类型标注；3.9 及以下会语法报错 |
| pywinpty | 是（仅驱动脚本） | 安装：python -m pip install pywinpty；只支持 Windows |
| PowerShell 5.1+ | 是（被控端默认 Shell） | 也可在新建会话时指定 --shell cmd |
| UU远程客户端主程序保持运行 | 是 | 大多数查询与控制命令需要主程序；仅 --version 不需要 |

## 安装

1. 主控端安装 UU远程：Windows V4.43.0+，macOS V4.45.0+。
2. 被控端安装并登录 UU远程，确认设备在线。
3. 安装 Python 3.10+ 与 pywinpty：

~~~powershell
python -m pip install pywinpty
~~~

4. 运行自检：

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/find-uuyc.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uu-status.ps1
~~~

## 快速开始

~~~powershell
# 列表里找到 deviceId
uuyc-cli device list --json

# 在远程电脑执行命令
python scripts/uu-remote.py DEVICE_ID ops "hostname; whoami"
~~~

输出末尾的 __EXIT__:<码> 是远端命令退出码；驱动退出 0 只表示成功拿到结果。

## 文件结构

- SKILL.md：完整技能说明、触发条件、约束与故障排查。
- scripts/uu-remote.py：远程执行驱动。
- scripts/find-uuyc.ps1、scripts/uu-status.ps1：环境探测与自检。
- references/：CLI 参考、终端功能、驱动原理、故障排查、来源与验证记录。
- references/upstream/：官方文档原文离线存档。

## 安全边界

- 只操作已授权、已登录同一账号的设备。
- 不代输系统密码，不绕过锁屏验证。
- 删除、关机、改配置等破坏性命令先确认目标与范围。

详细说明见 [SKILL.md](SKILL.md)。
