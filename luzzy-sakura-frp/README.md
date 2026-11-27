# luzzy-sakura-frp

SakuraFrp 内网穿透与 Magpie 公网 API 的实操技能。

## 是什么

- 面向 Agent/运维人员的 SakuraFrp 使用手册：frpc、Windows 启动器、OpenAPI v4。
- 覆盖 TCP/HTTP(S) 隧道、`nyat.app` 免费域名、自动 HTTPS、访问认证、systemd。
- 包含一个完整的 Magpie 公网 API 实操样例：局域网目标 + 专用 gateway key + 自动 HTTPS。

## 前置条件

| 依赖 | 必需 | 用途 | 缺失时的表现 |
| --- | --- | --- | --- |
| `frpc`（SakuraFrp 分发版） | 是 | 启动隧道 | `frpc: command not found` |
| SakuraFrp 账户与访问密钥 | 是 | 登录节点 | `frpc` 报认证失败 |
| Magpie（仅 Magpie 章节） | 否 | 本地 LLM 网关 | `curl 127.0.0.1:3425/api/hello` 失败 |
| `curl` | 是 | 验证 HTTP/HTTPS | 无法执行示例检查 |
| `systemctl`（Linux） | 否 | 守护进程 | 仅影响 systemd 章节 |
| PowerShell 5+（Windows） | 否 | 启动器/服务检查 | 仅影响 Windows 示例 |

安装方式见 [ch02](chapters/ch02-install-and-credentials.md)。

## 怎么用

1. 先读 [SKILL.md](SKILL.md) 的“先判三件事”和“快速决策”。
2. 按场景进入对应章节。
3. 需要完整 Magpie 配置时，直接看 [实操样例](references/practical/magpie-public-api-walkthrough.md)。
4. 命令中的 `<...>` 全部是占位符，执行前替换。

## 文件结构
```text
luzzy-sakura-frp/
├── SKILL.md
├── README.md
├── glossary.md
├── patterns.md
├── cheatsheet.md
├── chapters/
│   ├── ch01-interface-selection.md
│   ├── ...
│   └── ch10-troubleshooting.md
└── references/
    ├── sources/       # 官方文档快照与 OpenAPI
    └── practical/     # Magpie 公网 API 实操
```
## 来源与许可

- SakuraFrp 官方文档：`https://doc.natfrp.com/`
- SakuraFrp OpenAPI：`https://api.natfrp.com/docs/openapi.yaml`
- Magpie 官方接入文档：`https://usemagpie.ai/docs/integrate`
- 各来源版本、抓取日期和许可说明见 [notice-source.md](notice-source.md)。

官方文档版权归各自权利人所有；本技能中的原创整理部分用于内部运维参考。请在使用前核对官方页面是否已更新。
