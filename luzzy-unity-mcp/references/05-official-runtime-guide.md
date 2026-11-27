# Official Runtime Guide

This guide records the official MCP for Unity installation, transport, tool-group, custom-tool, security, and version facts used by this skill. Read it when setting up a project, diagnosing a connection, choosing HTTP or stdio, or checking whether the bundled vendor snapshot is current.

All official pages were checked on 2026-11-25. The vendor snapshot in `vendor/MCPForUnity` is version `10.3.1-beta.7`; upstream stable was `10.3.0` and upstream beta was `10.3.1-beta.11` on that date.

## Source Map

| Topic | Official URL |
|---|---|
| Product overview and architecture | <https://coplaydev.github.io/unity-mcp/> |
| Installation and prerequisites | <https://coplaydev.github.io/unity-mcp/getting-started/install> |
| HTTP and stdio transports | <https://coplaydev.github.io/unity-mcp/architecture/transports> |
| Tool groups | <https://coplaydev.github.io/unity-mcp/guides/tool-groups> |
| Custom tools | <https://coplaydev.github.io/unity-mcp/guides/custom-tools> |
| Complete tool reference | <https://coplaydev.github.io/unity-mcp/reference/tools> |
| Security policy | <https://github.com/CoplayDev/unity-mcp/blob/beta/SECURITY.md> |
| Source repository | <https://github.com/CoplayDev/unity-mcp> |

## Compatibility and Installation

Official prerequisites:

| Requirement | Required | Notes |
|---|---|---|
| Unity Editor | Yes | 2021.3 LTS or newer; product page states the range 2021.3 through 6.x LTS |
| Python | Yes, for the local server | 3.10 or newer |
| `uv` | Yes, for the local server | The setup wizard can install or guide installation |
| MCP client | Yes | Claude Desktop, Claude Code, Cursor, VS Code Copilot, GitHub Copilot CLI, Windsurf, Cline, OpenClaw, and others |
| `git` on `PATH` | Only for the Git URL install path | Unity Package Manager runs Git; a missing Git produces a package-manager Git command error |

Official install options:

1. **Git URL (fastest):** Unity Package Manager → **Add package from git URL**.
   - Stable: `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main`
   - Beta: `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#beta`
   - Pin a release when reproducibility matters: replace `#main` with the release tag, for example `#v10.3.0`.
2. **Unity Asset Store:** add MCP for Unity to My Assets, then import it through Package Manager → My Assets.
3. **OpenUPM:** `openupm add com.coplaydev.unity-mcp`.

How to check the running versions:

- Unity package: read `MCPForUnity/package.json` from the installed UPM package.
- HTTP server: `GET http://localhost:8080/health`; the JSON response contains `status`, `timestamp`, and `version`.
- stdio server: check the installed `mcpforunityserver` Python distribution version in the environment the client launches.

After import, the setup wizard opens automatically. Confirm Python and `uv`, click **Done**, select the detected clients, and click **Configure Selected**. Reopen the panel through **Window → MCP for Unity** to start or stop the server, switch transport, or reconfigure clients. The status panel reads `Connected` when the wiring is complete.

## HTTP and stdio

| Decision | HTTP | stdio |
|---|---|---|
| Default | Yes | No |
| Multiple clients sharing one Unity Editor | Yes | No; a new client replaces the previous connection |
| Multiple Unity instances from one client | Yes | Yes |
| Remote or container hosting | Yes | No |
| Setup complexity | Slightly higher when networking is involved | Lowest |
| Client isolation | Per `client_id`, session-keyed state | Process-local state |
| Claude Desktop | Not supported | Required; MCP for Unity selects stdio automatically |

HTTP details:

- Endpoint: `http://localhost:8080/mcp`.
- Architecture: one Python process with a shared WebSocket hub at `/hub/plugin`; multiple MCP clients can connect concurrently.
- Each client gets a `client_id`; active instance and tool-group visibility are session-scoped.
- `set_active_instance` requires the `Name@hash` form over HTTP. Stdio also permits the port-number shorthand because instance state is process-local.

stdio details:

- The MCP client spawns a dedicated Python process over stdin/stdout; the Python process talks to Unity over the legacy TCP bridge.
- Example client command: `uvx --from mcpforunityserver mcp-for-unity --transport stdio`.
- Single-agent only; no native session isolation and no remote hosting.

Switch transport in Unity through **Window → MCP for Unity → Settings**, choose HTTP or stdio, and click **Configure All Detected Clients**. Changing transport changes the client configuration shape, so reconnect the client after switching.

## Tool Groups

MCP for Unity exposes 50 tools across 10 groups. Only `core` is enabled by default; the other groups are opt-in.

| Group | Default | Scope |
|---|---|---|
| `core` | Enabled, always on | Scene, GameObject, script, asset, editor, build, package, physics, and infrastructure tools |
| `animation` | Off | Animator, AnimationClip, and 2D sprite-sheet animation |
| `ui` | Off | UI Toolkit UXML, USS, UIDocument, and visual-tree inspection |
| `vfx` | Off | VFX Graph, shaders, and procedural textures |
| `scripting_ext` | Off | `execute_code` and ScriptableObject management |
| `testing` | Off | Unity Test Framework runner and async test jobs |
| `probuilder` | Off | ProBuilder modeling; requires `com.unity.probuilder` |
| `profiling` | Off | Profiler sessions, counters, memory snapshots, and Frame Debugger |
| `docs` | Off | Unity API reflection and documentation lookup |
| `asset_gen` | Off | AI asset generation with bring-your-own key, model import, and Blender Bridge |

Session actions:

```text
manage_tools(action="list_groups")
manage_tools(action="activate", group="vfx")
manage_tools(action="deactivate", group="vfx")
manage_tools(action="sync")
manage_tools(action="reset")
```

- `sync` re-reads the per-tool toggle UI at **Window > MCP for Unity > Tools**.
- `reset` restores the defaults, leaving only `core` enabled.
- The Editor's per-tool toggle controls server-side visibility; `manage_tools` controls per-session visibility. They are related but not the same state.
- v10.3.0 startup behavior differs by transport: HTTP disables non-default groups at server startup, while stdio starts with all groups enabled because the legacy bridge cannot send `register_tools`; both then sync with the Unity Editor's per-tool states. After `activate`, `deactivate`, or `sync`, re-list tools instead of assuming the initial surface.

The full tool catalog, grouped exactly as the official reference, is:

| Group | Tools |
|---|---|
| core (30) — 资产与场景 | `manage_asset`, `manage_gameobject`, `manage_components`, `manage_prefabs`, `manage_scene`, `find_gameobjects` |
| core (30) — 脚本与编辑器 | `apply_text_edits`, `batch_execute`, `create_script`, `debug_request_context`, `delete_script`, `execute_custom_tool`, `execute_menu_item`, `find_in_file`, `get_sha`, `manage_editor`, `manage_script`, `manage_script_capabilities`, `refresh_unity`, `script_apply_edits`, `validate_script` |
| core (30) — 构建与运行 | `manage_build`, `manage_camera`, `manage_graphics`, `manage_material`, `manage_packages`, `manage_physics`, `manage_tools`, `read_console`, `set_active_instance` |
| docs (2) | `unity_docs`, `unity_reflect` |
| probuilder (1) | `manage_probuilder` |
| profiling (1) | `manage_profiler` |
| scripting_ext (2) | `execute_code`, `manage_scriptable_object` |
| testing (2) | `get_test_job`, `run_tests` |
| ui (1) | `manage_ui` |
| vfx (3) | `manage_shader`, `manage_texture`, `manage_vfx` |
| animation (2) | `manage_animation`, `manage_sprite` |
| asset_gen (6) | `blender_bridge`, `generate_audio`, `generate_image`, `generate_model`, `import_model`, `import_model_file` |

## Custom Tool Authoring

Custom tools are C# Editor extensions. They must compile in an Editor assembly, so put the source in any folder named `Editor/` inside the Unity project.

```csharp
using Newtonsoft.Json.Linq;
using MCPForUnity.Editor.Helpers;
using MCPForUnity.Editor.Tools;

[McpForUnityTool("my_custom_tool")]
public static class MyCustomTool
{
    public static object HandleCommand(JObject @params)
    {
        return new { success = true };
    }

    public class Parameters
    {
        [ToolParameter("Target object name", Required = false)]
        public string target { get; set; }
    }
}
```

- The handler is static and receives a `JObject`; return a serializable object.
- Use `[McpForUnityTool(RequiresPolling = true, PollAction = "status")]` for long-running work.
- The start action returns `new PendingResponse("message", pollIntervalSeconds)`. The Python middleware polls `status` automatically and defaults to a 10-minute timeout.
- The poll action must return `_mcp_status` set to `pending`, `complete`, or `error`. The middleware calls the `PollAction` string exactly as written, with no case conversion.
- Persist long-running job state with `McpJobStateStore` so progress survives a domain reload.
- Project-scoped tools are discovered through `mcpforunity://custom-tools` and invoked by `execute_custom_tool`. When project-scoped tools are disabled on the server, the same tools are registered as ordinary MCP tools.

## Security and Network Defaults

The project's security policy is fail-closed:

- Local HTTP binds to loopback only: `127.0.0.1`, `localhost`, and `::1`.
- Binding `0.0.0.0` or `::` requires **Advanced Settings → Allow LAN Bind (HTTP Local)**.
- Remote HTTP requires `https://`. Plaintext remote HTTP requires **Allow Insecure Remote HTTP** and should be treated as a deliberate risk.
- Remote-hosted mode requires API-key authentication.
- Report vulnerabilities privately to `security@coplay.dev`; the project aims to acknowledge within 3 business days and give an initial assessment within 10 business days.
- Supported versions are the latest `main` and latest `beta`; older releases are unsupported.

Tool-level safety boundaries:

- `execute_code` compiles C# inside the Editor. `safety_checks=true` blocks known dangerous patterns such as `File.Delete`, `Process.Start`, and infinite loops, but the official reference explicitly says it is **not a full sandbox** and that advanced bypass is possible.
- `batch_execute` runs multiple commands but is not transactional. A later failure does not roll back earlier commands. In the v10.3.x Unity handler, commands run sequentially on the main thread, `failFast` defaults to `false`, and a requested `parallel=true` only logs a warning and returns `parallelApplied=false`; the default batch limit is 25 and the hard maximum is 100.
- `manage_editor(action="deploy_package")` copies the configured MCPForUnity source into the installed package location and triggers recompilation without a confirmation dialog. `restore_package` returns to the pre-deployment backup.
- `manage_packages` mutations can trigger domain reload; removal checks dependents and requires `force=true` to override a dependent warning.
- `asset_gen` provider keys are stored in the Unity Editor's Generative settings, not in the MCP bridge or client. Generation and import are asynchronous jobs and should be polled with `job_id`.

## Version and Update Status

| Item | Value |
|---|---|
| Vendored package | `com.coplaydev.unity-mcp` version `10.3.1-beta.7` |
| Vendored package location | `vendor/MCPForUnity` |
| Vendored snapshot commit | `not a git snapshot` (vendor copy has no `.git`) |
| Snapshot date | `2026-11-03` (directory timestamp) |
| Latest stable release | `v10.3.0`, published `2026-10-04T02:52:24Z`, tag commit `aa5fc638d623f56178d50329d9ad8c541a57fe66` |
| Upstream `main` at check | `81542a7e86292b5c4c21b1782c5af23b567f45ce`, `2026-10-19`, package `10.3.0` |
| Upstream `beta` at check | `19b66ecef4ac3a9be22a7a62ea21accb975c39e7`, `2026-11-17`, package `10.3.1-beta.11` |
| Local vs upstream | Local beta snapshot is four beta increments behind upstream beta |
| Beta diff detail | PARTIAL: the public compare page for baseline `41f6671...19b66ec` shows 37 commits across 23 files (5 package files), including Windows Unicode paths, Console log categorization, Blender parameters, Prefab default directory, and timeout error propagation; the API compare response failed and the full diff was not reviewed |

The stable and beta release channels are separate. A project using the `#beta` branch should update both the Unity package and the Python server from the same channel; the setup wizard configures the server, while the package is resolved by Unity Package Manager.

## Known Limits and Verification Notes

- The official homepage advertises 50 tools, 25 resources, and 24 auto-configured clients. The actual tool list and resource set can change between releases; the live resources are authoritative.
- Official docs describe the current beta branch. The vendored `10.3.1-beta.7` may not contain every beta.11 behavior documented here.
- The public compare page shows the aggregate `41f6671...19b66ec` change summary, but the complete file-by-file diff was not reviewed. Treat unlisted beta.8-beta.11 behavior changes as unknown and mark deep diff review `NOT_RUN`.
- Examples in `01-tools-reference.md` and `03-workflows.md` are templates; validate the live schema with `debug_request_context`, `mcpforunity://tool-groups`, and the active tool's response before relying on a parameter shape.
