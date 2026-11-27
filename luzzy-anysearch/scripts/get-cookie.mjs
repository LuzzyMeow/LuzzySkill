#!/usr/bin/env node
/**
 * get-cookie.mjs - 安全地获取 B站登录 Cookie（SESSDATA），不打印明文、不落盘到工作区（除非 --save）
 *
 * 用法：
 *   node get-cookie.mjs                       # 自动：先试 Tabbit 浏览器，再试本机 Chromium 系浏览器
 *   node get-cookie.mjs --source tabbit       # 只用 Tabbit（推荐：能直接读到 httpOnly 的 SESSDATA）
 *   node get-cookie.mjs --source chromium     # 只用本机 Chromium 系浏览器（Chrome/Edge/Tabbit/其他）
 *   node get-cookie.mjs --show                # 同时打印 cookie 明文（谨慎）
 *   node get-cookie.mjs --save                # 写入与脚本同目录的 bili_cookie.txt（bili.mjs 会自动读取）
 *
 * 为什么用 Tabbit：Tabbit 是本机安装的浏览器，它的 Playwright 接口可以直接读出已经登录的
 * httpOnly cookie，不需要解密 Chrome 的加密数据库，也不需要用户手动导出——最省事、最不容易出错。
 * 为什么需要 Chromium 回退：没有装 Tabbit 的机器上仍可用（DPAPI + AES-256-GCM 解密）。
 * 安全性：只读取 cookie，不发送任何写操作请求；cookie 明文默认不打印。
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
const has = (n) => argv.includes('--' + n);
const val = (n, d) => { const i = argv.indexOf('--' + n); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const SOURCE = val('source', 'auto');
const log = (...a) => console.error(...a);

/* ---------------- 校验 cookie ---------------- */
async function verify(sess, dede) {
  const headers = { 'User-Agent': UA, Referer: 'https://www.bilibili.com/', Cookie: 'SESSDATA=' + sess + (dede ? '; DedeUserID=' + dede : '') };
  const res = await fetch('https://api.bilibili.com/x/web-interface/nav', { headers });
  const j = await res.json();
  const d = j.data || {};
  return { isLogin: Boolean(d.isLogin), uname: d.uname || null, mid: d.mid || null, code: j.code };
}
function sessExpiry(sess) {
  try {
    const parts = decodeURIComponent(sess).split(',');
    if (parts.length >= 2 && /^[0-9]{9,}$/.test(parts[1])) return new Date(Number(parts[1]) * 1000).toISOString();
  } catch {}
  return null;
}

/* ---------------- 方案一：Tabbit ---------------- */
function tabbitCliPath() {
  const candidates = [
    process.env.TABBIT_CLI,
    path.join(process.env.LOCALAPPDATA || '', 'Tabbit', 'LocalAgent', 'bin', 'tabbit-cli.exe'),
    path.join(os.homedir(), '.local', 'bin', 'tabbit-cli'),
  ].filter(Boolean);
  for (const c of candidates) if (fs.existsSync(c)) return c;
  return null;
}
function fromTabbit() {
  const cli = tabbitCliPath();
  if (!cli) throw new Error('未找到 tabbit-cli（未安装 Tabbit？下载：https://www.tabbit.ai/ ）。也可改用 --source chromium 或手动设置 BILI_SESSDATA。');
  const payload = [
    "const cookies = await context.cookies('https://www.bilibili.com');",
    "const get = (n) => ((cookies.find((c) => c.name === n) || {}).value) || '';",
    "return { SESSDATA: get('SESSDATA'), DedeUserID: get('DedeUserID'), buvid3: get('buvid3'), bili_jct: get('bili_jct') };",
  ].join('\n');
  const reqId = 'cookie-' + Date.now();
  const r = spawnSync(cli, ['nodejs', '--task', 'B站cookie', '--request-id', reqId, '--timeout-ms', '120000'], { input: payload, encoding: 'utf8', maxBuffer: 32 * 1024 * 1024 });
  if (r.error) throw new Error('调用 tabbit-cli 失败：' + r.error.message);
  const out = (r.stdout || '').trim();
  if (!out) throw new Error('tabbit-cli 无输出。stderr：' + (r.stderr || '').slice(0, 300) + '（提示：请确认 Tabbit 已安装并已登录 B站）');
  let parsed = null;
  try { parsed = JSON.parse(out); } catch { throw new Error('无法解析 tabbit-cli 输出：' + out.slice(0, 200)); }
  const value = (parsed.result && parsed.result.value) || parsed.value || parsed;
  if (!value || !value.SESSDATA) {
    if (/AUTHENTICATION_REQUIRED/.test(out)) throw new Error('Tabbit 未登录 B站（错误码 AUTHENTICATION_REQUIRED）：请先在 Tabbit 里打开并登录 bilibili.com。');
    throw new Error('Tabbit 中未找到 SESSDATA。请在 Tabbit 浏览器里登录 bilibili.com 后重试。');
  }
  return { sess: value.SESSDATA, dede: value.DedeUserID || '', buvid3: value.buvid3 || '', source: 'tabbit' };
}

/* ---------------- 方案二：本机 Chromium 系浏览器 ---------------- */
function dpapiUnprotect(buf) {
  const tmpIn = path.join(os.tmpdir(), 'bili_dp_in_' + Date.now() + '.bin');
  fs.writeFileSync(tmpIn, buf);
  const ps = [
    '$ErrorActionPreference = "Stop";',
    'Add-Type -AssemblyName System.Security;',
    '$b = [System.IO.File]::ReadAllBytes("' + tmpIn.replace(/"/g, '') + '");',
    '$o = [System.Security.Cryptography.ProtectedData]::Unprotect($b, $null, "CurrentUser");',
    '[BitConverter]::ToString($o).Replace("-","")',
  ].join(' ');
  const r = spawnSync('powershell', ['-NoProfile', '-NonInteractive', '-Command', ps], { encoding: 'utf8' });
  try { fs.unlinkSync(tmpIn); } catch {}
  const hex = (r.stdout || '').trim();
  if (!/^[0-9A-Fa-f]{32,}$/.test(hex)) throw new Error('DPAPI 解密失败（PowerShell 输出：' + (r.stderr || r.stdout || '').slice(0, 200) + '）');
  return Buffer.from(hex, 'hex');
}
function findCookieDbs() {
  const roots = [process.env.LOCALAPPDATA, process.env.APPDATA].filter(Boolean);
  const found = [];
  const skip = /^(node_modules|\.git|Cache|Code Cache|GPUCache|Service Worker|Extensions)$/i;
  function walk(dir, depth) {
    if (depth > 4) return;
    let entries = [];
    try { entries = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
    for (const e of entries) {
      if (!e.isDirectory() || skip.test(e.name)) continue;
      const p = path.join(dir, e.name);
      if (e.name === 'Network') {
        const c = path.join(p, 'Cookies');
        if (fs.existsSync(c)) found.push(c);
        continue;
      }
      walk(p, depth + 1);
    }
  }
  for (const r of roots) walk(r, 0);
  return found;
}
function localStateFor(cookieDb) {
  let dir = path.dirname(cookieDb);      // .../Profile/Network
  for (let i = 0; i < 4; i++) {
    dir = path.dirname(dir);
    const ls = path.join(dir, 'Local State');
    if (fs.existsSync(ls)) return ls;
  }
  return null;
}
function decryptChromiumValue(blob, key) {
  if (!blob || blob.length === 0) return '';
  const prefix = blob.subarray(0, 3).toString('latin1');
  if (prefix === 'v10' || prefix === 'v11') {
    const nonce = blob.subarray(3, 15);
    const tag = blob.subarray(blob.length - 16);
    const data = blob.subarray(15, blob.length - 16);
    const d = crypto.createDecipheriv('aes-256-gcm', key, nonce);
    d.setAuthTag(tag);
    const out = Buffer.concat([d.update(data), d.final()]);
    // 新版 Chrome 在明文前加了 32 字节域绑定前缀
    const text = out.length > 32 ? out.subarray(32).toString('utf8') : out.toString('utf8');
    return text.replace(/\u0000+$/, '');
  }
  return blob.toString('utf8');
}
async function fromChromium() {
  const dbs = findCookieDbs();
  log('扫描到 ' + dbs.length + ' 个 Chromium cookie 数据库，逐个检查 SESSDATA…');
  for (const db of dbs) {
    const ls = localStateFor(db);
    if (!ls) continue;
    let key = null;
    try {
      const state = JSON.parse(fs.readFileSync(ls, 'utf8'));
      const enc = Buffer.from(state.os_crypt.encrypted_key, 'base64').subarray(5); // 去掉 "DPAPI" 前缀
      key = dpapiUnprotect(enc);
    } catch { continue; }
    let rows = [];
    const tmpDb = path.join(os.tmpdir(), 'bili_cookies_' + Date.now() + '.sqlite');
    try {
      fs.copyFileSync(db, tmpDb); // 复制，避免浏览器占用/锁定
      const { DatabaseSync } = await import('node:sqlite');
      const conn = new DatabaseSync(tmpDb);
      rows = conn.prepare("SELECT host_key, name, value, encrypted_value FROM cookies WHERE name IN ('SESSDATA','DedeUserID','buvid3')").all();
      conn.close();
    } catch (e) { log('  跳过（无法读取）：' + db + ' → ' + e.message); }
    finally { try { fs.unlinkSync(tmpDb); } catch {} }
    const pick = (name) => {
      const row = rows.find((x) => x.name === name && /bilibili\.(com|cn)$/.test((x.host_key || '').replace(/^\./, '')));
      if (!row) return '';
      if (row.value) return row.value;
      try { return decryptChromiumValue(Buffer.from(row.encrypted_value), key); } catch { return ''; }
    };
    const sess = pick('SESSDATA');
    if (!sess) continue;
    const dede = pick('DedeUserID');
    const exp = sessExpiry(sess);
    log('  候选：' + db + '  过期时间=' + (exp || '未知'));
    if (exp && Date.parse(exp) < Date.now()) { log('    已过期，跳过'); continue; }
    const v = await verify(sess, dede);
    if (v.isLogin) return { sess: sess, dede: dede, buvid3: pick('buvid3'), source: 'chromium:' + db };
    log('    服务端判定未登录，跳过');
  }
  throw new Error('本机 Chromium 系浏览器中没有可用的 B站登录态。请在浏览器里登录 bilibili.com，或用 --source tabbit。');
}

/* ---------------- 主流程 ---------------- */
(async () => {
  let result = null;
  const tryOne = async (fn, name) => { try { const r = await fn(); const v = await verify(r.sess, r.dede); if (!v.isLogin) throw new Error('服务端判定未登录（cookie 可能已过期）'); return Object.assign(r, v); } catch (e) { log('[' + name + '] 失败：' + e.message); return null; } };
  if (SOURCE === 'tabbit') result = await tryOne(fromTabbit, 'tabbit');
  else if (SOURCE === 'chromium') result = await tryOne(fromChromium, 'chromium');
  else {
    result = await tryOne(fromTabbit, 'tabbit');
    if (!result) result = await tryOne(fromChromium, 'chromium');
  }
  if (!result) { console.error('未能获取有效的 B站登录态。'); process.exit(1); }
  if (has('save')) {
    const file = path.join(HERE, 'bili_cookie.txt');
    fs.writeFileSync(file, 'SESSDATA=' + result.sess + '; DedeUserID=' + result.dede + '\n', { mode: 0o600 });
    log('已写入 ' + file + '（请勿提交到 git）');
  }
  const out = { source: result.source, uname: result.uname, mid: result.mid, sessLen: result.sess.length, expiry: sessExpiry(result.sess), saved: has('save') ? path.join(HERE, 'bili_cookie.txt') : null };
  if (has('show')) out.cookie = 'SESSDATA=' + result.sess + '; DedeUserID=' + result.dede;
  console.log(JSON.stringify(out, null, 2));
})().catch((e) => { console.error('[错误] ' + e.message); process.exit(1); });
