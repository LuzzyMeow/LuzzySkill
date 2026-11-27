#!/usr/bin/env node
/**
 * wmcp.mjs — 用命令行调用 Windows-MCP 的全部工具（零依赖，Node 18+）
 *
 * 为什么需要它：Windows-MCP 平时是作为 MCP 服务端挂在 DSH 里的（mcp__windows__*），
 * 但脚本、批量操作、排错、以及 DSH 没重启时，用命令行直接说一句话更快、也更好复现。
 *
 * 用法：
 *   node wmcp.mjs check                              # 握手，打印 serverInfo + 工具数
 *   node wmcp.mjs list                               # 列出全部工具（名称 + 一行说明）
 *   node wmcp.mjs schema Snapshot Click              # 打印指定工具的完整 JSON Schema
 *   node wmcp.mjs call Snapshot --args "{\"use_ui_tree\":false,\"display\":[0]}"
 *   node wmcp.mjs call Click --args-file args.json   # 参数多时写文件，避免引号地狱
 *   node wmcp.mjs shot --out <临时目录>/shot.png      # 截屏并落盘成 png
 *
 * 环境变量：WMCP_EXE 覆盖可执行文件路径；WMCP_TIMEOUT 覆盖默认超时（毫秒）。
 *
 * 注意（实测）：PowerShell 5.1 会把传给原生 exe 的 JSON 参数里的双引号吃掉，
 * 所以本脚本推荐用 --args-file，或经 pwsh 调用时把 JSON 放在环境变量里。
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const DEFAULT_EXE = path.join(os.homedir(), ".local", "bin", "windows-mcp.exe");
const EXE = process.env.WMCP_EXE || (fs.existsSync(DEFAULT_EXE) ? DEFAULT_EXE : "windows-mcp.exe");
const PROTO = "2024-11-05";
const DEFAULT_TIMEOUT = Number(process.env.WMCP_TIMEOUT || 120000);

const clean = (s) => String(s).replace(/[\uD800-\uDFFF\uFFFD]/g, "");

function usage(code = 0) {
  console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("*/")[0].split("/**")[1].replace(/^ \* ?/gm, ""));
  process.exit(code);
}

class Client {
  constructor(exe) {
    this.proc = spawn(exe, ["serve"], { stdio: ["pipe", "pipe", "pipe"], windowsHide: true });
    this.buf = "";
    this.pending = new Map();
    this.nextId = 1;
    this.stderr = "";
    this.proc.stderr.on("data", (d) => { this.stderr += d.toString(); });
    this.proc.stdout.on("data", (d) => {
      this.buf += d.toString();
      let i;
      while ((i = this.buf.indexOf("\n")) >= 0) {
        const line = this.buf.slice(0, i).trim();
        this.buf = this.buf.slice(i + 1);
        if (!line) continue;
        let msg; try { msg = JSON.parse(line); } catch { continue; }
        if (msg.id != null && this.pending.has(msg.id)) {
          const p = this.pending.get(msg.id);
          this.pending.delete(msg.id);
          msg.error ? p.reject(new Error(clean(JSON.stringify(msg.error)))) : p.resolve(msg.result);
        }
      }
    });
    this.proc.on("error", (e) => { console.error("cannot start windows-mcp: " + e.message); process.exit(3); });
  }
  request(method, params, timeoutMs = DEFAULT_TIMEOUT) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => { this.pending.delete(id); reject(new Error("timeout after " + timeoutMs + "ms: " + method)); }, timeoutMs);
      this.pending.set(id, {
        resolve: (r) => { clearTimeout(timer); resolve(r); },
        reject: (e) => { clearTimeout(timer); reject(e); },
      });
      this.proc.stdin.write(JSON.stringify({ jsonrpc: "2.0", id, method, params }) + "\n");
    });
  }
  notify(method, params) { this.proc.stdin.write(JSON.stringify({ jsonrpc: "2.0", method, params }) + "\n"); }
  async init() {
    const r = await this.request("initialize", { protocolVersion: PROTO, capabilities: {}, clientInfo: { name: "wmcp-cli", version: "1.0.0" } }, 30000);
    this.notify("notifications/initialized", {});
    return r;
  }
  kill() { try { this.proc.kill(); } catch {} }
}

/** 把工具返回的 content[] 打印出来；图片落盘并报告路径。 */
function emit(result, opts) {
  if (opts.json) { console.log(clean(JSON.stringify(result, null, 2))); return 0; }
  let saved = [];
  const parts = [];
  for (const c of result?.content ?? []) {
    if (c.type === "text") parts.push(c.text);
    else if (c.type === "image") {
      const out = opts.out || ("wmcp-shot-" + Date.now() + ".png");
      fs.writeFileSync(out, Buffer.from(c.data, "base64"));
      saved.push(out + " (" + fs.statSync(out).size + " bytes)");
    } else parts.push(JSON.stringify(c));
  }
  console.log(clean(parts.join("\n")) || clean(JSON.stringify(result)));
  for (const s of saved) console.log("saved image: " + s);
  if (result?.isError) return 2;
  return 0;
}

function parseArgs(argv) {
  const o = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--json") o.json = true;
    else if (a === "--args") o.args = argv[++i];
    else if (a === "--args-file") o.argsFile = argv[++i];
    else if (a === "--out") o.out = argv[++i];
    else if (a === "--timeout") o.timeout = Number(argv[++i]);
    else o._.push(a);
  }
  return o;
}

const [cmd, ...rest] = process.argv.slice(2);
const opts = parseArgs(rest);
const toolArgs = opts.argsFile ? JSON.parse(fs.readFileSync(opts.argsFile, "utf8")) : opts.args ? JSON.parse(opts.args) : {};

if (!cmd || cmd === "help" || cmd === "-h" || cmd === "--help") usage(0);

const client = new Client(EXE);
let code = 0;
try {
  const info = await client.init();
  if (cmd === "check") {
    const tools = await client.request("tools/list", {});
    console.log("serverInfo: " + JSON.stringify(info.serverInfo));
    console.log("protocolVersion: " + info.protocolVersion);
    console.log("tools: " + tools.tools.length);
    for (const t of tools.tools) console.log("  - " + t.name + ": " + String(t.description || "").split("\n")[0].slice(0, 90));
  } else if (cmd === "list") {
    const tools = await client.request("tools/list", {});
    console.log(tools.tools.length + " tools");
    for (const t of tools.tools) console.log("  " + t.name + " — " + String(t.description || "").split("\n")[0].slice(0, 110));
  } else if (cmd === "schema") {
    const tools = await client.request("tools/list", {});
    const want = opts._.length ? opts._ : tools.tools.map((t) => t.name);
    for (const name of want) {
      const t = tools.tools.find((x) => x.name.toLowerCase() === String(name).toLowerCase());
      console.log(t ? JSON.stringify({ name: t.name, description: t.description, inputSchema: t.inputSchema }, null, 2) : "no such tool: " + name);
    }
  } else if (cmd === "call") {
    const tool = opts._[0];
    if (!tool) { console.error("usage: wmcp.mjs call <ToolName> [--args '<json>'] [--args-file f]"); code = 1; }
    else {
      const res = await client.request("tools/call", { name: tool, arguments: toolArgs }, opts.timeout || DEFAULT_TIMEOUT);
      code = emit(res, opts);
    }
  } else if (cmd === "shot") {
    const res = await client.request("tools/call", { name: "Screenshot", arguments: toolArgs }, opts.timeout || DEFAULT_TIMEOUT);
    code = emit(res, { ...opts, out: opts.out });
  } else { console.error("unknown command: " + cmd); usage(1); }
} catch (e) {
  console.error("ERROR " + clean(e.message));
  code = 1;
} finally {
  client.kill();
}
process.exitCode = code;
