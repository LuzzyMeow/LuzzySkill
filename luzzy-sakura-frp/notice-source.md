# 上游来源与许可说明

本技能包含对以下官方文档的本地 Markdown 快照，用于离线检索与审计。快照不是上游官方发布物，不能替代原文。

## SakuraFrp 官方文档

| 项目 | 内容 |
| --- | --- |
| 名称 | SakuraFrp 帮助文档 |
| 站点 | https://doc.natfrp.com/ |
| 运营方 | SakuraFrp / Natfrp |
| 抓取日期 | 2026-11-25（Asia/Shanghai） |
| 快照位置 | `references/sources/01-docs-index.md` 至 `10-faq-frpc.md`、`13-frpc-manual.md` 至 `16-faq-launcher.md` |
| 版本 | 网页快照，`not a git snapshot` |
| 许可 | 上游页面未在正文中声明统一 SPDX 许可；按原站点版权使用，详见 https://www.natfrp.com/policy/tos |
| 本地变更 | 移除导航/脚本/样式；正文链接与图片改为绝对地址；修正 Cloudflare 邮件保护造成的 `frpc@.service` 文本错误；为可移植性将示例绝对路径改为占位符或相对路径；压缩多余空行与行尾空白；将一个内嵌 base64 截图另存为 `references/sources/assets/02-frpc-usage-inline-1.png` |

## SakuraFrp OpenAPI

| 项目 | 内容 |
| --- | --- |
| 名称 | SakuraFrp API v4 OpenAPI schema |
| URL | https://api.natfrp.com/docs/openapi.yaml |
| 抓取日期 | 2026-11-25（Asia/Shanghai） |
| 版本 | OpenAPI 3.0.3，API 4.1.0 |
| 快照位置 | `references/sources/11-sakurafrp-openapi.yaml` |
| 许可 | 文档头部声明 `GNU Affero General Public License v3.0`（AGPL-3.0），见 https://www.gnu.org/licenses/agpl-3.0.en.html |
| 本地变更 | 无，按服务器返回的 YAML 原样保存 |

## Magpie 官方文档

| 项目 | 内容 |
| --- | --- |
| 名称 | Integrate your app with a local OpenAI, Anthropic and Gemini gateway |
| URL | https://usemagpie.ai/docs/integrate |
| 仓库 | https://github.com/yetone/magpie |
| 抓取日期 | 2026-11-25（Asia/Shanghai） |
| 版本 | 网页快照，`not a git snapshot`；仓库参考文档见 `docs/reference.md` |
| 快照位置 | `references/sources/12-magpie-integrate.md` |
| 许可 | 上游项目为开源项目；具体许可以仓库 LICENSE 为准（使用前核对 https://github.com/yetone/magpie/blob/main/LICENSE） |
| 本地变更 | 移除导航/脚本/样式；正文链接与图片改为绝对地址；删除重复页面标题并将超长段落折行；压缩多余空行与行尾空白 |

## 使用边界

- 本地快照只用于本技能检索；对外分发时请重新核对上游许可。
- 官方页面可能随时更新，执行前应访问原始 URL。
- 本技能不包含任何真实访问密钥、Magpie `lanKey`、gateway key 或私有域名。
