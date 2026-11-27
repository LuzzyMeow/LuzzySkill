# 03 · uu-remote.py 驱动实现

本文件解释 scripts/uu-remote.py 的工作原理、协议流程、错误码和二次开发边界。脚本本身约 253 行，
只依赖 Python 标准库和 pywinpty；不需要安装 UU远程 SDK。

## 1. 它解决什么问题

uuyc-cli 的 term new/attach 与 lterm new/attach 都要求 **交互式 TTY**。用普通管道调用时，
CLI 会报 "new and attach require an interactive terminal"，退出码为 0 但不会创建或接入会话。
因此脚本用 pywinpty 建立 ConPTY 伪终端，让 CLI 认为自己运行在真实终端中，再通过伪终端收发数据。

这不是破解或绕过权限：伪终端只是满足 CLI 的交互式要求，登录、锁屏验证、设备在线等检查仍由 UU远程执行。

## 2. 运行流程

1. **定位 CLI**：依次检查 --cli 参数、UUYC_CLI 环境变量、PATH、Windows 注册表
   HKLM\SOFTWARE\Netease\GameViewerSetup 的 instDir，以及常见安装目录。
2. **判断会话**：调用 lterm has（本机）或 term -d DEVICE has（远程），以退出码判断：
   0=存在且可接入，1=不存在；102/105/超时会重试 4 次、每次间隔 12 秒。
3. **选择动作**：存在则 attach，不存在则 new。会话名由调用者提供，必须符合 CLI 的命名规则。
4. **建立 ConPTY**：PtyProcess.spawn 启动 uuyc-cli，尺寸 50 行 × 240 列。
5. **等待提示符**：最多 100 秒，检测类似 "C:\目录>" 的 PowerShell 提示符；
   如果没有出现且输出末尾含 password/密码/Passcode，则判定被控端锁屏，返回错误码 3。
6. **发送包装命令**：把用户命令包进 PowerShell 脚本，先记录代码页，执行命令并捕获输出与
   $LASTEXITCODE，把输出转成 UTF-8 再 Base64，最后用 marker+Base64+退出码 的形式打印。
7. **回收结果**：等待 marker 出现在输出中，按 marker 后的 Base64 与退出码解析，本地解码后
   写到 stdout，并在末尾追加 __EXIT__:<code>。然后强制结束伪终端，避免残留 CLI 进程。
8. **清理**：脚本只结束自己启动的伪终端进程，不 kill 远端会话；会话保留供下次 attach。

## 3. 输出协议

远端执行的实际输出会先转 UTF-8，再 Base64，避免被控端代码页（常见 GBK）导致中文乱码。
本地 stdout 形如：

~~~text
<远端命令的原始输出>
__EXIT__:0
~~~

__EXIT__ 后是 PowerShell 的 $LASTEXITCODE；如果命令是原生命令且没有设置退出码，可能为空或沿用上一条命令的值。
调用方应把 __EXIT__ 当作参考，不要把它当成本地进程的退出码：驱动自身的退出码见下一节。

## 4. 驱动退出码

| 退出码 | 含义 | 处理建议 |
|---|---|---|
| 0 | 已拿到远端输出与 __EXIT__ | 继续解析 __EXIT__ |
| 3 | 没有等到提示符，或检测到锁屏密码提示 | 先解锁被控端或在 UU远程客户端完成验证，再重试 |
| 4 | 未捕获到结束标记 | 命令可能仍在运行、输出过大或远端窗口异常；检查远端会话并重试 |
| 5 | has 查询失败（重试后仍失败） | 检查设备在线、登录状态、网络与限流 |
| 6 | 缺少 pywinpty | 执行 python -m pip install pywinpty |

驱动不会把远端命令的非零退出码直接映射为自己的退出码；它始终尝试输出 __EXIT__，以便调用方区分
“驱动失败”和“命令执行失败”。

## 5. 关键实现细节与坑

### 5.1 pywinpty 的 read 返回类型

不同版本的 pywinpty 可能返回 str 或 bytes。脚本统一把 str 按 UTF-8 编码成 bytes 再进队列；
否则同一批 chunks 混用类型会在 b"".join 时抛 TypeError。

### 5.2 提示符出现得比进程启动晚

新建会话时 PowerShell 可能要 2 秒左右才打印第一个提示符。早期版本用“静默 1.5 秒”判断就绪，
会在提示符前发送命令，表现为命令只回显、不执行。现在改为等待提示符正则，超时 100 秒。

### 5.3 marker 回显误判

如果 marker 是固定字符串，PowerShell 会先把命令本身回显出来，脚本可能把回显误认为命令完成。
解决：marker 由 "__LEADB64_" + 随机 token + "_" 在远端拼接生成，命令回显中不包含完整 marker。

### 5.4 中文乱码

被控端代码页可能是 GBK；直接把中文输出通过伪终端回传，本地按 UTF-8 解码会乱码。
解决：远端先 [Console]::OutputEncoding 设为当前代码页，输出经 Out-String 后转 UTF-8 字节再 Base64；
本地按 UTF-8 解码。本地 stdout 也必须 reconfigure 为 UTF-8，否则 Windows 控制台可能二次乱码。

### 5.5 限流

短时间内重复建连，被控端可能返回错误码 105（操作过于频繁，请稍后再试）。脚本对 has 查询做 4 次重试，
每次 12 秒；但 new/attach 本身没有自动重试。批量任务应在两次建连之间留出间隔，避免触发限流。

## 6. 二次开发建议

- 需要并发执行多台设备时，每台设备单独一个驱动进程；不要在同一进程里共享 pywinpty 实例。
- 需要长时间运行的任务，建议创建独立会话后 detach，稍后用 attach 查看输出；不要把驱动进程当作守护进程。
- 需要结构化输出时，可在远端命令末尾自行输出 JSON，再在本地解析 __EXIT__ 之前的文本。
- 需要文件传输时，优先使用 PowerShell 的 Base64 分块或已有文件共享通道；不要试图通过终端粘贴大二进制。
- 不要在命令中拼接未转义的用户输入；驱动把命令原样交给 PowerShell，注入风险由调用方负责。

## 7. 安全边界

驱动只应操作**你拥有或获得明确授权**的设备。它会：
- 使用当前登录的 UU远程账号与设备列表；
- 通过 CLI 建立真实终端会话；
- 执行调用者提供的任意 PowerShell 命令。

它不会：
- 绕过登录、锁屏验证或设备授权；
- 读取或保存 UU远程账号密码；
- 自动清理远端会话（需要调用方显式 kill）。

在生产环境使用前，先用只读命令（hostname、whoami、Get-Date）验证目标设备和会话，再执行变更操作。

## 8. 相关文件

- CLI 命令：[01-cli-reference.md](01-cli-reference.md)
- 终端功能：[02-terminal-feature.md](02-terminal-feature.md)
- 故障排查：[04-troubleshooting.md](04-troubleshooting.md)
