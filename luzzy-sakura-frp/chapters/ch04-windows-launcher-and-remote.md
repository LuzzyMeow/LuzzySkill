# 第 4 章：Windows 启动器与远程管理

## Core Idea

Windows 启动器由 GUI 和核心服务组成。真正常驻、开机自启的是 `SakuraFrpService.exe`，不是 `SakuraLauncher.exe`。远程管理应使用 **Remote Management V2**，而不是把 WebUI 暴露到公网。

## Frameworks Introduced

### 启动器组件

| 组件 | 作用 |
| --- | --- |
| `SakuraLauncher.exe` | 现代 GUI 启动器 |
| `LegacyLauncher.exe` | 旧版 GUI |
| `SakuraFrpService.exe` | Windows 核心服务，实际管理 frpc |
| `natfrp-service` | Linux/FreeBSD 核心服务 |
| `natfrp-service.app` | macOS 核心服务 |

### 运行模式

| 模式 | 是否需登录 | 适用 |
| --- | --- | --- |
| 用户模式 | 需要用户登录 | 桌面日常使用 |
| 系统服务 | 不需要登录 | 无人值守、开机自启、远程管理 |

## Key Concepts

- **工作目录**：Windows 服务默认 `%PROGRAMDATA%\SakuraFrpService`；包含 `config.json`、`Logs/`、`FrpcWorkingDirectory/`、`Update/`、`Temp/`、`lock.pid`。
- **`FrpcWorkingDirectory`**：自动 HTTPS 的证书文件就放这里（不是启动器安装目录）。
- **WebUI**：本地管理页面，不是给公网用的；官方明确禁止通过 frp 转发。
- **Remote V2**：3.0+ 的远程管理，端到端加密，支持 TOTP。

## Mental Models

1. **“GUI 是遥控器，服务才是发动机。”** 关掉 GUI 不影响服务模式下的隧道。
2. **“服务目录 = 排错目录。”** 找不到日志和证书时，先看 `%PROGRAMDATA%\SakuraFrpService`。
3. **“远程管理不是端口映射。”** 不要给 WebUI 做 0.0.0.0 监听或 frp 隧道。

## Anti-patterns

- 把 `webui_host` 改成 `0.0.0.0` 并在路由器上映射端口。
- 通过 frp 把启动器 WebUI 暴露给外网。
- 在用户目录找服务日志。
- 同时运行 GUI 启动器和手写 frpc，造成重复隧道。

## Code Examples

### 核心服务命令
```powershell
# 查看帮助
& "$env:ProgramFiles\SakuraFrp\SakuraFrpService.exe" --help

# 查看版本
& "$env:ProgramFiles\SakuraFrp\SakuraFrpService.exe" --version
& "$env:ProgramFiles\SakuraFrp\SakuraFrpService.exe" --version-full

# 安装/卸载服务
& "$env:ProgramFiles\SakuraFrp\SakuraFrpService.exe" --install
& "$env:ProgramFiles\SakuraFrp\SakuraFrpService.exe" --uninstall
```
### 服务状态
```powershell
Get-Service SakuraFrpService
Get-Content "$env:PROGRAMDATA\SakuraFrpService\Logs\*.log" -Tail 100
```
### Remote V2 检查
```text
启动器 → 设置 → 远程管理 → 启用
认证方式：nonce 或 totp
日志关键字：远程管理连接成功
```
## Reference Tables

| 配置字段 | 含义 |
| --- | --- |
| `token` | 访问密钥 |
| `auto_start_tunnels` | 自动启动的隧道 ID 列表 |
| `frpc_log_level` | frpc 日志等级 |
| `remote_management` | 是否启用远程管理 |
| `remote_management_key` | E2E 密钥（用 `remote-kdf` 生成） |
| `remote_management_auth_mode` | `nonce` 或 `totp` |
| `webui_host` / `webui_port` | 本地 WebUI 监听地址/端口 |
| `webui_pass` | WebUI 密码 |
| `webui_cert` / `webui_cert_key` | WebUI 证书 |

## Worked Example

Windows 小主机放在家里，需要从公司管理：

1. 安装启动器，勾选“安装为系统服务”。
2. 登录 Token，勾选 Magpie 对应隧道。
3. 设置 Remote V2 的 E2E 密码，认证方式选 TOTP。
4. 确认 `Get-Service SakuraFrpService` 为 Running。
5. 在公司用面板的远程管理入口连接，确认日志出现 `远程管理连接成功`。
6. 不要在路由器上给 `webui_port` 做端口映射。

## Key Takeaways

- `SakuraFrpService.exe` 才是常驻进程。
- 服务模式的工作目录是 `%PROGRAMDATA%\SakuraFrpService`。
- WebUI 只能本地用；远程用 Remote V2。
- 证书放 `FrpcWorkingDirectory`。

## Connects To

- 自动 HTTPS 与证书 → [ch06](ch06-https-domains-and-certificates.md)
- 访问认证 → [ch07](ch07-access-auth-and-security.md)
- Remote V2 官方快照 → [05-launcher-remote-v2.md](../references/sources/05-launcher-remote-v2.md)
