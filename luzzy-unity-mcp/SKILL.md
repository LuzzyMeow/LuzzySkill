---
name: luzzy-unity-mcp
description: 通过 MCP for Unity 操作 Unity Editor，覆盖场景、GameObject、组件、C# 脚本、资源、Prefab、UI、测试、构建、包管理与编辑器自动化。当用户要求创建或修改 Unity 场景与对象、编辑并验证脚本、排查编译或 Console 错误、运行测试、截图检查画面、切换多 Unity 实例或补充自定义 C# MCP 工具时使用。不用于与 Unity 无关的普通 C# 问题、Blender 内部建模（改用 blender-to-unity 子技能）或 MCP for Unity 服务器自身源码开发。
---

# luzzy-unity-mcp · Unity Editor MCP Operator Guide

Use this skill to operate a live Unity Editor through MCP for Unity tools and `mcpforunity://` resources. Read the relevant resource before acting, verify with Console or a screenshot, and treat all templates as adaptable examples rather than fixed schemas.

## 前置条件

| 依赖 | 必需 | 缺失后果（可观察症状） | 安装或检查 |
|---|---|---|---|
| Unity Editor 2021.3 LTS+ | 是 | 包无法解析或编译；`project/info` 的 `unityVersion` 低于支持范围 | Unity Hub 安装 2021.3 LTS+ |
| MCP for Unity 包 com.coplaydev.unity-mcp | 是 | 没有 `mcpforunity://` 资源，工具列表中无 `manage_*`；Unity 菜单无 `Window > MCP for Unity` | Package Manager → Add package from git URL 或 Asset Store |
| 已连接 Unity 的 MCP 服务器 | 是 | `mcpforunity://editor/state` 读取失败、连接被拒绝或工具调用超时 | 打开 `Window > MCP for Unity`，启动 Bridge/HTTP Server |
| 支持 MCP 的客户端 | 是 | 会话中完全没有 Unity MCP 工具或资源 | 在 MCP 客户端配置 `http://localhost:8080/mcp` 或 stdio |
| Python 3.10+ 与 uv（本地服务器） | 条件必需 | `uvx`/`uv` 不存在，HTTP 或 stdio 服务器无法启动 | 安装 uv，并由 MCP for Unity 自动创建服务器环境 |
| localhost:8080 可监听（HTTP） | 条件必需 | 客户端报 `connection refused` 或端口占用 | 关闭占用端口的进程，或在 Advanced Settings 改端口 |
| ProBuilder、Cinemachine、glTFast、Test Framework | 否 | 对应 `manage_probuilder`、Cinemachine 相机、glTF 导入或测试工具报未安装 | 按需通过 Package Manager 安装 |

All dependencies missing: only this `SKILL.md` and the reference documents remain readable; no live Unity action can run.

## Template Notice

Examples in `references/03-workflows.md` and `references/01-tools-reference.md` are reusable templates. They may be inaccurate across Unity versions, package setups (UGUI/TMP/Input System), and project-specific conventions. Please check console, compilation errors, or use screenshot after implementation.

Before applying a template:
- Validate targets/components first via resources and `find_gameobjects`.
- Treat names, enum values, and property payloads as placeholders to adapt.

## Quick Start: Resource-First Workflow

**Always read relevant resources before using tools.** This prevents errors and provides the necessary context.

```
1. Check editor state     → mcpforunity://editor/state
2. Understand the scene   → mcpforunity://scene/gameobject-api
3. Find what you need     → find_gameobjects or resources
4. Take action            → tools (manage_gameobject, create_script, script_apply_edits, apply_text_edits, validate_script, delete_script, get_sha, etc.)
5. Verify results         → read_console, manage_camera(action="screenshot"), resources
```

**If a tool you need is not in your tool list, it is not necessarily missing.** Check these before troubleshooting the connection:

- **Project custom tools** (C# `[McpForUnityTool]`): with project-scoped tools enabled on the server, they are *not* callable by name. List them via `mcpforunity://custom-tools` and run them with `execute_custom_tool(tool_name="...", parameters={...})`. With it disabled, they are registered as ordinary tools and appear in your list.
- **Disabled tool groups**: over HTTP, a session starts with only the `core` group enabled. Over stdio, all groups start enabled and are then synced to the tool toggles in the Unity editor, so a tool can still be hidden. `manage_tools(action="list_groups")` shows the groups, `manage_tools(action="activate", group="...")` enables one.

## Connection, Version, and Tool Visibility

The official documentation was checked on 2026-11-25. This skill's vendored package snapshot is `10.3.1-beta.7`; upstream stable was `10.3.0` and upstream beta was `10.3.1-beta.11` on that date. The Python server and Unity package must both be running and their versions should be kept in the same release channel.

| Transport | Use when | Endpoint and behavior |
|---|---|---|
| HTTP (default) | Multiple MCP clients share one Unity Editor, or the server is remote | `http://localhost:8080/mcp`; one Python process, shared WebSocket hub at `/hub/plugin`, per-client `client_id` and session state |
| stdio | One client drives one server with the least setup | Client launches the server process; instance state and tool-group state are process-local |

- HTTP binds to loopback (`127.0.0.1`, `::1`) by default. LAN binding requires explicit **Allow LAN Bind**; remote HTTP requires HTTPS and API-key authentication. Do not relax these defaults without the user's explicit request.
- The package exposes 50 tools in 10 groups. `core` is always enabled; `animation`, `ui`, `vfx`, `scripting_ext`, `testing`, `probuilder`, `profiling`, `docs`, and `asset_gen` are off by default. HTTP sessions start with only the default groups; stdio sessions start with all groups, then sync with the Editor's per-tool toggles.
- Use `manage_tools(action="list_groups")`, then `manage_tools(action="activate", group="...")`; `deactivate`, `sync`, and `reset` are also available. A tool that is absent from the list may be in a disabled group rather than missing; re-list after changing visibility.
- `debug_request_context()` returns `client_id`, `session_id`, and the FastMCP request meta dump; use it to diagnose routing when several clients or Unity instances are connected.
- `batch_execute` accepts up to 25 commands by default and 100 hard maximum. Commands run sequentially on the main thread; `parallel=true` is a compatibility hint that logs a warning, and `fail_fast` defaults to `false`.

## Safety Boundaries

| Tool or action | Risk | Required practice |
|---|---|---|
| `execute_code` | Compiles and runs arbitrary C# inside the Editor. `safety_checks=true` blocks known dangerous patterns but is **not a sandbox**; advanced bypass is possible. | Run only user-authorized code. Never treat `safety_checks` as isolation from the project or machine. |
| `batch_execute` | Not transactional; earlier commands persist if a later command fails. | Use `fail_fast=true` for dependent steps and verify state after a partial failure. |
| `manage_editor(action="deploy_package")` / `restore_package` | Copies package source into the installed package location, creates or restores a backup, and triggers recompilation; no confirmation dialog. | Obtain explicit user confirmation before deploying or restoring; verify the configured source path first. |
| `manage_packages` add/remove/embed | Changes project dependencies and can trigger domain reload; removal can be blocked by dependents. | Confirm dependency changes with the user; inspect `force=true` consequences before overriding a dependent warning. |
| `manage_asset` / `manage_gameobject` delete and scene validation repair | Destructive edits can remove objects, assets, missing scripts, or prefab links. | Confirm destructive targets; preview validation findings before `auto_repair`; re-check Console and scene state afterward. |
| `asset_gen` and `blender_bridge` | Long-running remote generation/import; API keys are stored in the Unity Editor, not the MCP bridge or client. | Poll the returned `job_id`; never ask for or print provider keys in chat or logs. |

## Critical Best Practices

### 1. After Writing/Editing Scripts: Wait for Compilation and Check Console

```python
# After create_script or script_apply_edits:
# Both tools already trigger AssetDatabase.ImportAsset + RequestScriptCompilation automatically.
# No need to call refresh_unity — just wait for compilation to finish, then check console.

# 1. Poll editor state until compilation completes
# Read mcpforunity://editor/state → wait until is_compiling == false

# 2. Check for compilation errors
read_console(types=["error"], count=10, include_stacktrace=True)
```

**Why:** Unity must compile scripts before they're usable. `create_script` and `script_apply_edits` already request asset import and compilation — calling `refresh_unity` afterward is redundant. A compile request does not guarantee success, so wait for `ready_for_tools` and check Console errors before using the script.

### 2. Use `batch_execute` for Multiple Operations

```python
# One MCP round trip for many commands; Unity still runs them sequentially.
batch_execute(
    commands=[
        {"tool": "manage_gameobject", "params": {"action": "create", "name": "Cube1", "primitive_type": "Cube"}},
        {"tool": "manage_gameobject", "params": {"action": "create", "name": "Cube2", "primitive_type": "Cube"}},
        {"tool": "manage_gameobject", "params": {"action": "create", "name": "Cube3", "primitive_type": "Cube"}}
    ],
    parallel=True  # Hint only: Unity may still execute sequentially
)
```

**Max 25 commands per batch by default (configurable in Unity MCP Tools window, max 100).** Use `fail_fast=True` for dependent operations.

**Tip:** Also use `batch_execute` for discovery — batch multiple `find_gameobjects` calls instead of calling them one at a time:
```python
batch_execute(commands=[
    {"tool": "find_gameobjects", "params": {"search_term": "Camera", "search_method": "by_component"}},
    {"tool": "find_gameobjects", "params": {"search_term": "Player", "search_method": "by_tag"}},
    {"tool": "find_gameobjects", "params": {"search_term": "GameManager", "search_method": "by_name"}}
])
```

### 3. Use Screenshots to Verify Visual Results

```python
# Basic screenshot (saves under Assets/Screenshots by default, returns file path only)
manage_camera(action="screenshot")

# Inline screenshot (returns base64 PNG directly to the AI)
manage_camera(action="screenshot", include_image=True)

# Use a specific camera and cap resolution for smaller payloads
manage_camera(action="screenshot", camera="MainCamera", include_image=True, max_resolution=512)

# Batch surround: captures front/back/left/right/top/bird_eye around the scene
manage_camera(action="screenshot", batch="surround", max_resolution=256)

# Batch surround centered on a specific object
manage_camera(action="screenshot", batch="surround", view_target="Player", max_resolution=256)

# Positioned screenshot: place a temp camera and capture in one call
manage_camera(action="screenshot", view_target="Player", view_position=[0, 10, -10], max_resolution=512)

# Scene View screenshot: capture what the developer sees in the editor
manage_camera(action="screenshot", capture_source="scene_view", include_image=True)

# Scene View framed on a specific object
manage_camera(action="screenshot", capture_source="scene_view", view_target="Canvas", include_image=True)
```

**Best practices for AI scene understanding:**
- Use `include_image=True` when you need to *see* the scene, not just save a file.
- Use `batch="surround"` for a comprehensive overview (6 angles, one command).
- Use `view_target`/`view_position` to capture from a specific viewpoint without needing a scene camera.
- Use `capture_source="scene_view"` to see the editor viewport (gizmos, wireframes, grid).
- Keep `max_resolution` at 256–512 to balance quality vs. token cost.

```python
# Agentic camera loop: point, shoot, analyze
manage_gameobject(action="look_at", target="MainCamera", look_at_target="Player")
manage_camera(action="screenshot", camera="MainCamera", include_image=True, max_resolution=512)
# → Analyze image, decide next action

# Multi-view screenshot (6-angle contact sheet)
manage_camera(action="screenshot_multiview", max_resolution=480)

# Scene View for editor-level inspection (shows gizmos, debug overlays, etc.)
manage_camera(action="screenshot", capture_source="scene_view", view_target="Player", include_image=True)
```

### 4. Check Console After Major Changes

```python
read_console(
    action="get",
    types=["error", "warning"],  # Focus on problems
    count=10,
    format="detailed"
)
```

### 5. Always Check `mcpforunity://editor/state` Before Complex Operations

```python
# Read mcpforunity://editor/state to check:
# - is_compiling: Wait if true
# - is_domain_reload_pending: Wait if true  
# - ready_for_tools: Only proceed if true
# - blocking_reasons: Why tools might fail
```

## Parameter Type Conventions

These are common patterns, not strict guarantees. `manage_components.set_property` payload shapes can vary by component/property; if a template fails, inspect the component resource payload and adjust.

### Vectors (position, rotation, scale, color)
```python
# Both forms accepted:
position=[1.0, 2.0, 3.0]        # List
position="[1.0, 2.0, 3.0]"     # JSON string
```

### Booleans
```python
# Both forms accepted:
include_inactive=True           # Boolean
include_inactive="true"         # String
```

### Colors
```python
# Auto-detected format:
color=[255, 0, 0, 255]         # 0-255 range
color=[1.0, 0.0, 0.0, 1.0]    # 0.0-1.0 normalized (auto-converted)
```

### Paths
```python
# Assets-relative (default):
path="Assets/Scripts/MyScript.cs"

# URI forms:
uri="mcpforunity://path/Assets/Scripts/MyScript.cs"
uri="file:///<absolute-project-path>/Assets/Scripts/file.cs"
```

## Core Tool Categories

| Category | Key Tools | Use For |
|----------|-----------|---------|
| **Scene** | `manage_scene`, `find_gameobjects` | Scene operations, finding objects. Multi-scene editing (additive load, close, set active, move GO between scenes), scene templates (`3d_basic`, `2d_basic`, `empty`, `default`), scene validation with `auto_repair`. For build settings, use `manage_build(action="scenes")`. |
| **Objects** | `manage_gameobject`, `manage_components` | Creating/modifying GameObjects |
| **Scripts** | `create_script`, `script_apply_edits`, `validate_script` | C# code management (auto-refreshes on create/edit) |
| **Assets** | `manage_asset`, `manage_prefabs` | Asset operations. **Prefab instantiation** is done via `manage_gameobject(action="create", prefab_path="...")`, not `manage_prefabs`. |
| **Editor** | `manage_editor`, `execute_menu_item`, `read_console` | Editor control, package deployment (`deploy_package`/`restore_package`), undo/redo (`undo`/`redo` actions) |
| **Testing** | `run_tests`, `get_test_job` | Unity Test Framework |
| **Batch** | `batch_execute` | Parallel/bulk operations |
| **Camera** | `manage_camera` | Unity Camera and Cinemachine; 7 presets. See [camera tools](references/01-tools-reference.md#camera-tools). |
| **Animation** | `manage_animation`, `manage_sprite` | Animator, clips and controllers; 2D sprite sheet slicing. Group off by default over HTTP. |
| **Graphics** | `manage_graphics` | 33 actions: volumes, baking, stats, pipeline and renderer features. See [graphics tools](references/01-tools-reference.md#graphics-tools). |
| **Packages** | `manage_packages` | Install, remove and search packages; manage scoped registries and dependencies. See [package tools](references/01-tools-reference.md#package-tools). |
| **Physics** | `manage_physics` | 21 actions for 3D/2D physics: settings, materials, joints, queries, forces and validation. See [physics tools](references/01-tools-reference.md#physics-tools). |
| **ProBuilder** | `manage_probuilder` | Editable 3D geometry; prefer ProBuilder shapes when the package is installed. See [ProBuilder Guide](references/04-probuilder-guide.md). |
| **UI** | `manage_ui`, `batch_execute` | UI Toolkit (UXML/USS/UIDocument) and uGUI. Read `mcpforunity://project/info` first. See [UI workflows](references/03-workflows.md#ui-creation-workflows). |
| **Docs** | `unity_reflect`, `unity_docs` | Live C# API reflection and official Unity docs. Trust reflection, then project assets, then docs. See [docs tools](references/01-tools-reference.md#docs-tools). |
| **More** | `manage_material`, `manage_texture`, `manage_shader`, `manage_vfx`, `manage_profiler`, `execute_code`, `manage_scriptable_object`, asset generation, model import, `blender_bridge` | Materials, VFX, profiling, in-editor C#, ScriptableObjects and asset generation. See [tools-reference.md](references/01-tools-reference.md). |

## Custom Tool Authoring

Project custom tools must compile in an Editor assembly and live under any folder named `Editor/` in the Unity project:

```csharp
[McpForUnityTool("my_custom_tool")]
public static class MyCustomTool
{
    public static object HandleCommand(JObject @params) { /* ... */ }

    public class Parameters
    {
        [ToolParameter("Target object name", Required = false)]
        public string target;
    }
}
```

- The class and handler are static; the method takes a `JObject` and returns an object the middleware can serialize.
- Use `[McpForUnityTool(RequiresPolling = true, PollAction = "status")]` for long-running work. Return `new PendingResponse("message", pollIntervalSeconds)` from the start action; the middleware polls `status` automatically with a default 10-minute timeout.
- Project-scoped tools are discovered through `mcpforunity://custom-tools` and invoked with `execute_custom_tool`; when project-scoped tools are disabled they appear as ordinary MCP tools.

Official reference: <https://coplaydev.github.io/unity-mcp/guides/custom-tools>

## Common Workflows

### Creating a New Script and Using It

```python
# 1. Create the script (requests import + compilation; success is not guaranteed)
create_script(
    path="Assets/Scripts/PlayerController.cs",
    contents="using UnityEngine;\n\npublic class PlayerController : MonoBehaviour\n{\n    void Update() { }\n}"
)

# 2. Wait for compilation to finish
# Read mcpforunity://editor/state → wait until is_compiling == false

# 3. Check for compilation errors
read_console(types=["error"], count=10)

# 4. Only then attach to GameObject
manage_gameobject(action="modify", target="Player", components_to_add=["PlayerController"])
```

### Finding and Modifying GameObjects

```python
# 1. Find by name/tag/component (returns IDs only)
result = find_gameobjects(search_term="Enemy", search_method="by_tag", page_size=50)

# 2. Get full data via resource
# mcpforunity://scene/gameobject/{instance_id}

# 3. Modify using the ID
manage_gameobject(action="modify", target=instance_id, position=[10, 0, 0])
```

### Running and Monitoring Tests

```python
# 1. Start test run (async)
result = run_tests(mode="EditMode", test_names=["MyTests.TestSomething"])
job_id = result["job_id"]

# 2. Poll for completion
result = get_test_job(job_id=job_id, wait_timeout=60, include_failed_tests=True)
```

## Pagination Pattern

Large queries return paginated results. Always follow `next_cursor`:

```python
cursor = 0
all_items = []
while True:
    result = manage_scene(action="get_hierarchy", page_size=50, cursor=cursor)
    all_items.extend(result["data"]["items"])
    if not result["data"].get("next_cursor"):
        break
    cursor = result["data"]["next_cursor"]
```

## Multi-Instance Workflow

When multiple Unity Editors are running:

```python
# 1. List instances via resource: mcpforunity://instances
# 2. Set active instance
set_active_instance(instance="MyProject@abc123")
# 3. All subsequent calls route to that instance
```

## Error Recovery

| Symptom | Cause | Solution |
|---------|-------|----------|
| Tools return "busy" | Compilation in progress | Wait, check `mcpforunity://editor/state` |
| "stale_file" error | File changed since SHA | Re-fetch SHA with `get_sha`, recompute the patch, retry |
| A write call times out | The response was lost; the operation may already have applied | Read `editor/state`, query the object or asset, and retry only if the change is absent |
| Connection lost | Domain reload or transport restart | Wait for `ready_for_tools`, then reconnect using `recommended_retry_after_ms` |
| Commands fail silently | Wrong instance | Check `debug_request_context` and `set_active_instance` |

## Reference Files

For detailed schemas and examples:

- **[01-tools-reference.md](references/01-tools-reference.md)**: Every tool's main actions, parameters, and examples, with links to the full parameter tables
- **[02-resources-reference.md](references/02-resources-reference.md)**: All available resources and their data
- **[03-workflows.md](references/03-workflows.md)**: Extended workflow examples and patterns
- **[04-probuilder-guide.md](references/04-probuilder-guide.md)**: ProBuilder modeling patterns
- **[05-official-runtime-guide.md](references/05-official-runtime-guide.md)**: Official install, transport, security, tool-group, custom-tool, and version notes with source URLs

Upstream registry, license, snapshot version, and local-change notes are recorded in [notice-source.md](notice-source.md).
