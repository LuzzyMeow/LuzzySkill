# 06 · 实测记录与未验证项

验证日期：2026-11-24。环境：Windows 11 64-bit 主控端，主机名 梓溪の大电脑；
uuyc-cli 4.48.3.5946 / appVersion V4.48.3；UU远程已登录、服务运行、网络已连接。
被控设备 ID：aeawsm4fpmapun6k（设备列表显示名 梓溪の小电脑，远端 hostname 为 晓羽の小电脑，两者不一致属正常，名称可被修改）。
Python 3.13.17，pywinpty 已安装。

## 1. 通过的测试

| 编号 | 测试 | 命令/方法 | 结果 |
|---|---|---|---|
| T1 | CLI 路径探测 | powershell -File scripts/find-uuyc.ps1 | 退出码 0，输出 uuyc-cli.exe 的完整路径 |
| T2 | 状态与设备列表 | powershell -File scripts/uu-status.ps1 | 退出码 0；version 4.48.3.5946；echo: hello；isLoggedIn=true；serviceStatus=running；列出 3 台设备 |
| T3 | 本机新建会话并执行 | python scripts/uu-remote.py local skillfinal "hostname; whoami; Write-Output '中文测试'" | 输出 梓溪の大电脑、梓溪の大电脑\administrator、中文测试，__EXIT__:0 |
| T4 | 本机会话重新接入 | 对同一 skillfinal 再次执行 hostname | 识别为 attach，输出 梓溪の大电脑，__EXIT__:0 |
| T5 | 本机退出码捕获 | python scripts/uu-remote.py local skillfinal 'cmd /c exit 7' | 输出 __EXIT__:7；驱动退出码 0 |
| T6 | 远程新建会话并执行 | python scripts/uu-remote.py aeawsm4fpmapun6k skillfinal_remote "hostname; whoami; Write-Output '远端中文测试'" | 输出 晓羽の小电脑、晓羽の小电脑\administrator、远端中文测试，__EXIT__:0 |
| T7 | 远程会话重新接入 | 对同一 skillfinal_remote 再次执行 hostname | 识别为 attach，输出 晓羽の小电脑，__EXIT__:0 |
| T8 | 会话清理 | lterm kill / term -d ... kill 逐个执行 | 本机会话全部变为 exited；远程 skillsmoke_remote、leadterm2、leadprobe 已 changed=true |
| T9 | 重命名后回归 | python scripts/uu-remote.py local finalcheck "hostname; whoami; Write-Output '中文测试'"；再执行 cmd /c exit 7 | 中文与 __EXIT__:0 正常；空输出场景输出 __EXIT__:7，驱动退出码 0 |

## 2. 实测中发现并修复的问题

### 2.1 空输出时结束标记解析失败

命令 cmd /c exit 7 不产生任何 stdout，Base64 为空，结束标记变成 marker 后紧跟两个下划线再加退出码。
初版正则要求 Base64 至少 4 个字符，导致驱动返回 4（未捕获到结束标记）。
修复：正则改为允许空 Base64（* 量词），复测输出 __EXIT__:7，驱动退出码 0。

### 2.2 提示符前缀兼容

部分 PowerShell 会显示 "PS C:\目录>"，初版正则只匹配 "C:\目录>"。
修复：提示符正则允许可选的 "PS " 前缀；本机与远程复测均正常。

### 2.3 PowerShell 脚本编码

无 BOM 的 UTF-8 .ps1 在 Windows PowerShell 5.1 下被按 GBK 解析，含中文注释时报
"The string is missing the terminator"。修复：find-uuyc.ps1 与 uu-status.ps1 全部改为 ASCII-only。

## 3. 未验证项（NOT_RUN）

以下项目未在本机实际执行，不得当作已验证：

- macOS 作为主控端：未测试；其 term new/attach 会调起主控端窗口，行为与 Windows 不同。
- macOS 作为被控端：未测试；官方称不会自动打开终端窗口，需 lterm attach。
- Linux 作为被控端：官方明确不支持；未测试，也不应尝试。
- Android/iOS 作为主控端：未测试；移动端输入与退出语义不同。
- UU远程客户端 GUI 的［设备详情］-［终端］入口：未测试；本技能验证的是同一后端的 CLI term/lterm 路径。
- 长时间任务分离运行超过一次简单重新接入：未测试；建议先用短任务验证。
- 大输出（接近 PTY 缓冲上限）与二进制输出：未测试；建议分块或落盘后再取。
- 被控端锁屏验证的自动验证流程：未测试；驱动只检测到密码提示后退出。

## 4. 测试数据清理

本机测试会话已全部 kill：skillfinal、finalcheck、skillsmoke、skillsmoke2、skillsmoke3、probenew1、
probenew2、probe3、leadtest2、leadtest3、leadtest4。清理后 lterm list 与远程 term list 均为 0 个会话。

远程测试会话：skillsmoke_remote、leadterm2、leadprobe 已 kill；skillfinal_remote 首次清理遇到 105，
等待限流窗口后单独重试，已 changed=true。测试产生的临时脚本 probe_attach.py、probe_new.py、
probe_write.py 已从临时目录删除。

## 5. 复现步骤

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/find-uuyc.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/uu-status.ps1
python scripts/uu-remote.py DEVICE_ID verify "hostname; whoami"
python scripts/uu-remote.py DEVICE_ID verify "cmd /c exit 7"
uuyc-cli term -d DEVICE_ID kill verify --json
~~~

注意：DEVICE_ID、verify 为占位符；执行前替换为实际设备与会话名。
