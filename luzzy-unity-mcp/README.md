# luzzy-unity-mcp

通过 MCP for Unity 让 AI 客户端操作 Unity Editor：读取场景与资源、创建和修改 GameObject/组件、编辑 C# 脚本、运行测试、管理包与构建，并用 Console 和截图验证结果。

## 适合谁

- 已经在 Unity 项目中安装 MCP for Unity，想让 Agent 执行 Editor 自动化。
- 需要多客户端共享一个 Unity Editor，或一个客户端切换多个 Unity 实例。
- 想补充项目自定义 C# MCP 工具，或排查工具组、连接与版本问题。

## 前置条件

| 依赖 | 必需 | 缺失后果（可观察症状） | 安装或检查 |
|---|---|---|---|
| Unity Editor 2021.3 LTS+ | 是 | 包无法解析或编译；`project/info` 的 `unityVersion` 低于支持范围 | Unity Hub 安装 2021.3 LTS+ |
| MCP for Unity 包 com.coplaydev.unity-mcp | 是 | 没有 `mcpforunity://` 资源；Unity 菜单没有 `Window > MCP for Unity` | Package Manager 添加 Git URL 或 Asset Store 导入 |
| 已连接 Unity 的 MCP 服务器 | 是 | 资源读取失败、连接被拒绝或工具调用超时 | `Window > MCP for Unity` 启动 Bridge/HTTP Server |
| 支持 MCP 的客户端 | 是 | 会话中没有 Unity MCP 工具或资源 | 配置 `http://localhost:8080/mcp` 或 stdio |
| Python 3.10+ 与 uv（本地服务器） | 条件必需 | `uvx`/`uv` 不存在，服务器无法启动 | 安装 uv；由 MCP for Unity 创建服务器环境 |
| localhost:8080 可监听（HTTP） | 条件必需 | 客户端报 `connection refused` 或端口占用 | 关闭占用端口的进程，或修改 Advanced Settings |
| ProBuilder、Cinemachine、glTFast、Test Framework | 否 | 对应工具报未安装或功能不可用 | 按需通过 Package Manager 安装 |

## 快速开始

1. 打开目标 Unity 项目，确认 `Window > MCP for Unity` 中的服务器状态为 `Connected`。
2. 在 MCP 客户端配置 HTTP 端点 `http://localhost:8080/mcp`；仅单客户端且 Claude Desktop 场景使用 stdio。
3. 读取 `mcpforunity://editor/state`，确认 `ready_for_tools=true`。
4. 如果需要的工具不在列表中，先调用 `manage_tools(action="list_groups")`，再激活对应工具组。
5. 执行操作后用 `read_console` 或 `manage_camera(action="screenshot")` 验证，不要只凭工具返回推断成功。

## 安全边界

- `execute_code` 会在 Unity Editor 中编译并执行 C#，`safety_checks` 不是 sandbox；只运行用户授权的代码。
- `batch_execute` 不是事务性的，后一条失败不会回滚前面的命令。
- `deploy_package`/`restore_package` 会替换已安装包并触发重编译，执行前必须取得用户确认。
- `manage_packages` 的变更可能触发 domain reload；删除依赖包前检查依赖关系。
- `asset_gen` 的提供商密钥保存在 Unity Editor，不要要求用户在聊天中粘贴密钥。

## 文件结构

- `SKILL.md`：技能入口、前置条件、连接方式、安全边界和常用工作流。
- `references/01-tools-reference.md`：全部内置工具的动作、参数和示例。
- `references/02-resources-reference.md`：`mcpforunity://` 资源字段与读取方式。
- `references/03-workflows.md`：扩展工作流与故障恢复模式。
- `references/04-probuilder-guide.md`：ProBuilder 建模流程。
- `references/05-official-runtime-guide.md`：官方安装、传输、工具组、自定义工具和安全策略摘要，附来源链接。
- `skills/blender-to-unity/`：Blender 模型交接子技能。
- `skills/mcp-source/`：切换 MCP for Unity 包源子技能。
- `vendor/MCPForUnity/`：MCP for Unity 的本地源码快照，`LICENSE` 为上游 MIT 全文。
- `notice-source.md`：上游版本、许可证、快照与同类项目核验记录。
- `LICENSE`：本技能整理内容的 MIT 许可证。

## 上游与许可

上游为 [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp)，代码使用 MIT 许可证（Copyright (c) 2025 CoplayDev）。分发时保留 `vendor/MCPForUnity/LICENSE` 和 `notice-source.md`。本技能整理文字同样按 MIT 使用。
