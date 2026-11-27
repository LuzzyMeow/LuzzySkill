#!/usr/bin/env node
/**
 * bili.mjs - Bilibili 视频工具箱（元数据 / AI字幕 / 评论 / 搜索 / 热门 / 排行榜 / 封面 / 下载）
 *
 * 用法示例：
 *   node bili.mjs watch BV1MfYez2E2J                 # 一站式：元数据 + AI字幕 + 热门评论
 *   node bili.mjs info BV1MfYez2E2J                  # 只要元数据
 *   node bili.mjs subtitle BV1MfYez2E2J --format srt # 字幕（默认优先 ai-zh）
 *   node bili.mjs comments BV1MfYez2E2J --limit 20 --replies 5
 *   node bili.mjs search "VRChat 改模" --limit 15
 *   node bili.mjs hot --limit 20
 *   node bili.mjs rank --limit 30                    # 排行榜
 *   node bili.mjs space 2796549                     # 列出 UP 主全部投稿（需 WBI 签名 + 登录 cookie）
 *   node bili.mjs space https://space.bilibili.com/2796549 --all --limit 100
 *   node bili.mjs cover BV1MfYez2E2J                 # 下载封面
 *   node bili.mjs download BV1MfYez2E2J --qn 80      # 下载视频（DASH，需 ffmpeg 合并）
 *
 * 视频参数可以是 BV 号、av 号或完整 URL。
 * Cookie：环境变量 BILI_SESSDATA / BILI_DEDEUSERID，或脚本目录下 bili_cookie.txt。
 * 先用 node get-cookie.mjs 获取（见 references/cookie.md）。
 *
 * 安全设计：全部为只读 GET；串行请求且请求间隔 >= BILI_GAP_MS（默认 2000ms）；
 * 带真实 UA 与 Referer；遇到 -352 / -412 立即停止，绝不重试轰炸。
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const REFERER = 'https://www.bilibili.com/';
const GAP = Number(process.env.BILI_GAP_MS || 2000);
const MIXIN_TAB = [46,47,18,2,53,8,23,32,15,50,10,31,58,3,45,35,27,43,5,49,33,9,42,19,29,28,14,39,12,38,41,13,37,48,7,16,24,55,40,61,26,17,0,1,60,51,30,4,22,25,54,21,56,59,6,63,57,62,11,36,20,34,44,52];
const WBI_CACHE_MS = 3600 * 1000;

/* ---------------- 参数解析 ---------------- */
const argv = process.argv.slice(2);
const cmd = argv[0];
const positional = [];
const flags = {};
for (let i = 1; i < argv.length; i++) {
  const a = argv[i];
  if (a.startsWith('--')) {
    const key = a.slice(2);
    const next = argv[i + 1];
    if (next === undefined || next.startsWith('--')) flags[key] = true;
    else { flags[key] = next; i++; }
  } else positional.push(a);
}
const flag = (name, def) => (flags[name] === undefined ? def : flags[name]);
const intFlag = (name, def) => { const v = Number(flag(name, def)); return Number.isFinite(v) ? v : def; };
const target = positional[0];

/* ---------------- cookie ---------------- */
function readCookie() {
  const out = { sess: '', dede: '' };
  if (process.env.BILI_SESSDATA) {
    out.sess = process.env.BILI_SESSDATA.trim();
    out.dede = (process.env.BILI_DEDEUSERID || '').trim();
  }
  const file = path.join(HERE, 'bili_cookie.txt');
  if (!out.sess && fs.existsSync(file)) {
    const first = fs.readFileSync(file, 'utf8').split(/\r?\n/).find((l) => l.trim() && !l.trim().startsWith('#'));
    if (first) for (const part of String(first).split(';')) {
      const idx = part.indexOf('=');
      if (idx < 0) continue;
      const k = part.slice(0, idx).trim(), v = part.slice(idx + 1).trim();
      if (k === 'SESSDATA') out.sess = v;
      if (k === 'DedeUserID') out.dede = v;
    }
  }
  return out;
}
const COOKIE = readCookie();
const cookieHeader = () => (COOKIE.sess ? 'SESSDATA=' + COOKIE.sess + (COOKIE.dede ? '; DedeUserID=' + COOKIE.dede : '') : '');
const hasCookie = () => Boolean(COOKIE.sess);

/* ---------------- 网络 ---------------- */
let lastAt = 0;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function throttle() { const wait = lastAt + GAP - Date.now(); if (wait > 0) await sleep(wait); lastAt = Date.now(); }

class BiliError extends Error {}

async function api(url, extraHeaders) {
  await throttle();
  const headers = Object.assign({ 'User-Agent': UA, Referer: REFERER }, extraHeaders || {});
  if (COOKIE.sess) headers.Cookie = cookieHeader();
  let res;
  try { res = await fetch(url, { headers }); }
  catch (e) { throw new BiliError('网络请求失败：' + e.message + ' | ' + url.slice(0, 120)); }
  const text = await res.text();
  let json = null;
  try { json = JSON.parse(text); } catch {}
  if (json && (json.code === -352 || json.code === -412)) {
    throw new BiliError('触发 B站风控（code ' + json.code + '）。已停止，不要再连续请求；等待数分钟或降低频率后重试。');
  }
  return { http: res.status, json, text, headers: res.headers };
}

/* ---------------- WBI 签名 ---------------- */
let wbiCache = null;
function md5(s) { return crypto.createHash('md5').update(s).digest('hex'); }
function mixinKey(imgKey, subKey) {
  const raw = imgKey + subKey;
  return MIXIN_TAB.map((n) => raw[n]).join('').slice(0, 32);
}
async function wbiKeys() {
  if (wbiCache && Date.now() - wbiCache.at < WBI_CACHE_MS) return wbiCache;
  const r = await api('https://api.bilibili.com/x/web-interface/nav');
  const img = String(r.json && r.json.data && r.json.data.wbi_img ? r.json.data.wbi_img.img_url : '');
  const sub = String(r.json && r.json.data && r.json.data.wbi_img ? r.json.data.wbi_img.sub_url : '');
  if (!img || !sub) throw new BiliError('无法获取 WBI 密钥（nav 接口异常）');
  const name = (u) => u.split('/').pop().split('.')[0];
  wbiCache = { imgKey: name(img), subKey: name(sub), at: Date.now(), loggedIn: Boolean(r.json && r.json.data && r.json.data.isLogin) };
  return wbiCache;
}
async function wbiQuery(params) {
  const keys = await wbiKeys();
  const all = Object.assign({}, params, { wts: Math.floor(Date.now() / 1000) });
  const query = Object.keys(all).sort().map((k) => encodeURIComponent(k) + '=' + encodeURIComponent(String(all[k]).replace(/[!'()*]/g, ''))).join('&');
  return query + '&w_rid=' + md5(query + mixinKey(keys.imgKey, keys.subKey));
}
async function wbiGet(base, params, extraHeaders) { return api(base + '?' + (await wbiQuery(params)), extraHeaders); }

/* ---------------- 解析输入 ---------------- */
function parseTarget(input) {
  const s = String(input || '').trim();
  const m = s.match(/BV[0-9A-Za-z]{10}/);
  if (m) return { bvid: m[0] };
  const av = s.match(/av([0-9]+)/i);
  if (av) return { aid: Number(av[1]) };
  throw new Error('无法识别视频标识：' + s + '（需要 BV 号、av 号或含它们的 URL）');
}

/* ---------------- 业务接口 ---------------- */
function cleanTitle(s) { return String(s == null ? '' : s).replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>'); }
function secToText(sec) { const s = Math.max(0, Math.floor(Number(sec) || 0)); const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = s % 60; return (h ? h + ':' + String(m).padStart(2, '0') : String(m)) + ':' + String(x).padStart(2, '0'); }

async function getView(t) {
  const params = t.bvid ? { bvid: t.bvid } : { aid: t.aid };
  const r = await wbiGet('https://api.bilibili.com/x/web-interface/wbi/view', params);
  if (!r.json || r.json.code !== 0) throw new BiliError('获取视频信息失败：code=' + (r.json && r.json.code) + ' msg=' + (r.json && r.json.message));
  return r.json.data;
}

async function apiInfo(t) {
  const d = await getView(t);
  const info = {
    bvid: d.bvid, aid: d.aid, cid: d.cid,
    title: d.title,
    desc: d.desc,
    duration: d.duration, duration_text: secToText(d.duration),
    pubdate: new Date(d.pubdate * 1000).toISOString(),
    owner: { mid: d.owner.mid, name: d.owner.name },
    stat: { view: d.stat.view, danmaku: d.stat.danmaku, reply: d.stat.reply, like: d.stat.like, coin: d.stat.coin, favorite: d.stat.favorite, share: d.stat.share },
    pic: String(d.pic || '').replace(/^http:/, 'https:').split('@')[0],
    pages: (d.pages || []).map((p) => ({ cid: p.cid, page: p.page, part: p.part, duration: p.duration })),
    subtitles: [],
  };
  return { info, raw: d };
}

async function apiSubtitles(bvid, cid) {
  const r = await wbiGet('https://api.bilibili.com/x/player/wbi/v2', { bvid: bvid, cid: cid });
  if (!r.json || r.json.code !== 0) throw new BiliError('获取播放器信息失败：code=' + (r.json && r.json.code));
  const data = r.json.data || {};
  const sub = data.subtitle || {};
  return { needLogin: Boolean(sub.need_login_subtitle), tracks: sub.subtitles || [] };
}
function pickTrack(tracks, prefer) {
  if (!tracks.length) return null;
  const want = prefer ? String(prefer).toLowerCase() : '';
  const byLan = (pred) => tracks.find((t) => pred(String(t.lan || '').toLowerCase()));
  if (want) { const exact = byLan((l) => l === want); if (exact) return exact; const part = byLan((l) => l.includes(want)); if (part) return part; }
  return byLan((l) => l.startsWith('ai')) || tracks[0];
}
async function fetchSubtitleJson(url) {
  const full = url.startsWith('//') ? 'https:' + url : url.replace(/^http:/, 'https:');
  const r = await api(full);
  if (r.http !== 200 || !r.json || !Array.isArray(r.json.body)) throw new BiliError('下载字幕失败（http ' + r.http + '）。字幕地址带签名且有时效，请立即重新获取后再下载。');
  return r.json.body;
}
function toSrt(body) {
  const ts = (sec) => { const ms = Math.round(Number(sec) * 1000); const h = Math.floor(ms / 3600000), m = Math.floor((ms % 3600000) / 60000), s = Math.floor((ms % 60000) / 1000), x = ms % 1000; return String(h).padStart(2, '0') + ':' + String(m).padStart(2, '0') + ':' + String(s).padStart(2, '0') + ',' + String(x).padStart(3, '0'); };
  return body.map((line, i) => (i + 1) + '\n' + ts(line.from) + ' --> ' + ts(line.to) + '\n' + line.content + '\n').join('\n');
}

async function apiComments(t, limit, replyLimit, includeReplies) {
  const d = await getView(t);
  const oid = d.aid;
  const mode = flag('mode', '3');
  const ps = Math.min(20, Math.max(1, limit));
  const r = await wbiGet('https://api.bilibili.com/x/v2/reply/wbi/main', { type: 1, oid: oid, mode: mode, ps: 20, pn: 1, plat: 1, web_location: 1315875 });
  if (!r.json || r.json.code !== 0) throw new BiliError('获取评论失败：code=' + (r.json && r.json.code) + '（-403 为权限不足；WBI 签名失效通常表现为 -352 或返回 v_voucher）');
  const list = (r.json.data && r.json.data.replies) || [];
  const root = (r.json.data && r.json.data.top_replies) || [];
  const seen = new Set();
  const out = [];
  for (const c of root.concat(list)) {
    if (!c || seen.has(c.rpid)) continue;
    seen.add(c.rpid);
    const item = {
      rpid: c.rpid, user: c.member && c.member.uname, mid: c.member && c.member.mid,
      like: c.like, ctime: c.ctime, rcount: c.rcount,
      message: c.content && c.content.message,
      replies: [],
    };
    if (includeReplies && replyLimit > 0 && c.rcount > 0) {
      const rr = await api('https://api.bilibili.com/x/v2/reply/reply?type=1&oid=' + oid + '&root=' + c.rpid + '&ps=' + Math.min(49, replyLimit) + '&pn=1');
      const children = (rr.json && rr.json.data && rr.json.data.replies) || [];
      item.replies = children.slice(0, replyLimit).map((x) => ({
        rpid: x.rpid, parent: x.parent_str, user: x.member && x.member.uname,
        like: x.like, message: x.content && x.content.message,
      }));
    }
    out.push(item);
    if (out.length >= limit) break;
  }
  return { aid: oid, title: d.title, comments: out.slice(0, limit) };
}

async function apiSearch(keyword, page, limit, order) {
  const params = { search_type: 'video', keyword: keyword, page: page, page_size: Math.min(50, Math.max(1, limit)) };
  if (order) params.order = order;
  const r = await wbiGet('https://api.bilibili.com/x/web-interface/wbi/search/type', params);
  if (!r.json || r.json.code !== 0) throw new BiliError('搜索失败：code=' + (r.json && r.json.code) + ' msg=' + (r.json && r.json.message) + '（-412 通常表示 Cookie 不足：需同时带 SESSDATA 与 buvid3；先访问一次 https://www.bilibili.com/ 可取到 buvid3）');
  const list = (r.json.data && r.json.data.result) || [];
  return list.map((v) => ({
    bvid: v.bvid, title: cleanTitle(v.title), author: v.author,
    duration: v.duration, play: v.play, danmaku: v.video_review,
    pubdate: v.pubdate ? new Date(v.pubdate * 1000).toISOString().slice(0, 10) : '',
    url: 'https://www.bilibili.com/video/' + v.bvid,
  }));
}
async function apiPopular(limit) {
  // 2026-10 起该接口要求 WBI 签名 + web_location 参数，否则一律返回 -352（与 cookie 无关，游客/登录都一样）
  const want = Math.max(1, limit);
  const collected = [];
  for (let pn = 1; pn <= 5 && collected.length < want; pn++) {
    const r = await wbiGet('https://api.bilibili.com/x/web-interface/popular', { ps: Math.min(50, want), pn: pn, web_location: 333.934 });
    if (!r.json || r.json.code !== 0) {
      if (collected.length) break;
      throw new BiliError('获取热门失败：code=' + (r.json && r.json.code) + '（该接口需要 WBI 签名与 web_location 参数；-352 表示请求被判风控，稍后再试）');
    }
    const page = (r.json.data && r.json.data.list) || [];
    if (!page.length) break;
    collected.push.apply(collected, page);
  }
  return collected.slice(0, want).map((v) => ({
    bvid: v.bvid, title: cleanTitle(v.title), owner: v.owner && v.owner.name,
    view: v.stat && v.stat.view, like: v.stat && v.stat.like, tname: v.tname, url: 'https://www.bilibili.com/video/' + v.bvid,
  }));
}
async function apiRanking(rid, limit, type) {
  // 实测：排行榜未登录一律 -352，必须带登录态
  if (!COOKIE.sess) throw new BiliError('排行榜接口需要登录态（未登录会返回 -352）：请先运行 node scripts/get-cookie.mjs --save');
  const r = await api('https://api.bilibili.com/x/web-interface/ranking/v2?rid=' + rid + '&type=' + (type || 'all'));
  if (!r.json || r.json.code !== 0) throw new BiliError('获取排行榜失败：code=' + (r.json && r.json.code));
  return ((r.json.data && r.json.data.list) || []).slice(0, limit).map((v, i) => ({
    rank: i + 1, bvid: v.bvid, title: cleanTitle(v.title), owner: v.owner && v.owner.name,
    score: v.score, view: v.stat && v.stat.view, url: 'https://www.bilibili.com/video/' + v.bvid,
  }));
}

/* ---------------- 下载 ---------------- */
function hasFfmpeg() { try { execFileSync('ffmpeg', ['-version'], { stdio: 'ignore' }); return true; } catch { return false; } }
async function apiPlayurl(bvid, cid, qn) {
  const r = await wbiGet('https://api.bilibili.com/x/player/wbi/playurl', { bvid: bvid, cid: cid, fnval: 4048, qn: qn, platform: 'pc', high_quality: 1 });
  if (!r.json || r.json.code !== 0) throw new BiliError('获取播放地址失败：code=' + (r.json && r.json.code) + ' msg=' + (r.json && r.json.message));
  return r.json.data;
}
async function streamToFile(url, file, onProgress, append) {
  await throttle();
  const res = await fetch(url, { headers: { 'User-Agent': UA, Referer: REFERER } });
  if (res.status !== 200 && res.status !== 206) throw new BiliError('下载失败 http ' + res.status + '（音视频流必须带 Referer: https://www.bilibili.com/，否则 CDN 返回 403）');
  const total = Number(res.headers.get('content-length') || 0);
  const chunks = [];
  let got = 0;
  for await (const chunk of res.body) { chunks.push(chunk); got += chunk.length; if (onProgress && total) onProgress(got, total); }
  const buf = Buffer.concat(chunks);
  if (append) fs.appendFileSync(file, buf);
  else fs.writeFileSync(file, buf);
  return buf.length;
}
async function apiDownloadMp4(t, qn, outDir, partIndex) {
  const d = await getView(t);
  const pages = d.pages || [];
  const page = partIndex ? pages.find((p) => p.page === partIndex) : pages[0];
  if (!page) throw new BiliError('第 ' + partIndex + 'P 不存在（该视频共 ' + pages.length + 'P）');
  const r = await wbiGet('https://api.bilibili.com/x/player/wbi/playurl', { bvid: d.bvid, cid: page.cid, fnval: 1, qn: qn, platform: 'pc', fourk: 0 });
  if (!r.json || r.json.code !== 0) throw new BiliError('获取播放地址失败：code=' + (r.json && r.json.code) + ' msg=' + (r.json && r.json.message));
  const data = r.json.data || {};
  const durl = (data.durl || []).slice().sort((a, b) => a.order - b.order);
  if (!durl.length) throw new BiliError('未取得 MP4 直链（该稿件可能不支持 MP4，请改用默认 DASH 模式）');
  const dir = outDir || path.join(process.cwd(), d.bvid);
  fs.mkdirSync(dir, { recursive: true });
  const suffix = pages.length > 1 ? '-p' + page.page : '';
  const file = path.join(dir, d.bvid + suffix + '-' + (data.quality || qn) + 'p.mp4');
  let total = 0;
  for (const seg of durl) total += await streamToFile(seg.url, file, null, total > 0);
  return { bvid: d.bvid, title: d.title, mode: 'mp4', quality: data.quality, qualityText: (data.accept_description || []).join(' / '), segments: durl.length, file: file, bytes: total, note: 'MP4 单文件（含音轨），无需 ffmpeg' };
}

async function apiDownload(t, qn, outDir, audioOnly, partIndex) {
  const d = await getView(t);
  const pages = d.pages || [];
  const page = partIndex ? pages.find((p) => p.page === partIndex) : pages[0];
  if (!page) throw new BiliError('第 ' + partIndex + 'P 不存在（该视频共 ' + pages.length + 'P）');
  const data = await apiPlayurl(d.bvid, page.cid, qn);
  const dash = data.dash || {};
  const videos = (dash.video || []).slice().sort((a, b) => b.bandwidth - a.bandwidth);
  const audios = (dash.audio || []).slice().sort((a, b) => b.bandwidth - a.bandwidth);
  const preferAvc = flag('codec', 'avc') === 'avc';
  const pickV = preferAvc ? (videos.find((v) => v.codecid === 7) || videos.find((v) => v.codecid === 12) || videos[0]) : videos[0];
  const pickA = audios[0];
  if (!pickV) throw new BiliError('未取得视频流（可能需要登录 cookie，或该视频为付费/会员内容）');
  const dir = outDir || path.join(process.cwd(), d.bvid);
  fs.mkdirSync(dir, { recursive: true });
  const suffix = pages.length > 1 ? '-p' + page.page : '';
  const out = { bvid: d.bvid, title: d.title, page: page.page, part: page.part, quality: data.quality, qualityText: (data.accept_description || []).join(' / '), files: [] };
  const vFile = path.join(dir, d.bvid + suffix + '-' + pickV.width + 'x' + pickV.height + (pickV.codecid === 7 ? '-avc' : pickV.codecid === 12 ? '-hevc' : '-av1') + '.m4s');
  const vBytes = await streamToFile(pickV.baseUrl, vFile);
  out.files.push({ kind: 'video', path: vFile, bytes: vBytes, codec: pickV.codecid, size: pickV.width + 'x' + pickV.height });
  let aFile = null;
  if (pickA) { aFile = path.join(dir, d.bvid + suffix + '-audio.m4s'); const aBytes = await streamToFile(pickA.baseUrl, aFile); out.files.push({ kind: 'audio', path: aFile, bytes: aBytes, bandwidth: pickA.bandwidth }); }
  if (audioOnly && aFile) return Object.assign(out, { note: '仅音频已下载：' + aFile });
  if (hasFfmpeg()) {
    const mp4 = path.join(dir, d.bvid + suffix + '.mp4');
    try {
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', vFile, '-i', aFile, '-c', 'copy', mp4], { stdio: 'ignore' });
      out.files.push({ kind: 'merged', path: mp4, bytes: fs.statSync(mp4).size });
      out.note = '已用 ffmpeg 合并为 mp4：' + mp4;
    } catch (e) { out.note = 'ffmpeg 合并失败，已保留分离的 m4s 文件（可用任意播放器/ffmpeg 手动合并）：' + e.message; }
  } else {
    out.note = '未检测到 ffmpeg，已保存 DASH 分离流（.m4s）。安装 ffmpeg 后可合并：ffmpeg -i video.m4s -i audio.m4s -c copy out.mp4';
  }
  return out;
}

/* ---------------- UP 主投稿列表（space） ---------------- */
function parseMid(input) {
  const s = String(input || '').trim();
  const m = s.match(/space\.bilibili\.com\/(\d+)/) || s.match(/^(\d+)$/);
  if (!m) throw new Error('无法识别 UP 主 mid：' + s + '（需要数字 mid 或含 mid 的空间 URL）');
  return Number(m[1]);
}
async function apiSpace(mid, ps, pn, order) {
  const r = await wbiGet(
    'https://api.bilibili.com/x/space/wbi/arc/search',
    { mid: mid, ps: ps, pn: pn, order: order, platform: 'web', web_location: 1550101 },
    { Referer: 'https://space.bilibili.com/' }
  );
  if (r.http === 412) throw new BiliError('space 接口返回 HTTP 412（= 本次请求没带 cookie）：配置 SESSDATA 后重试即可，**不需要等待风控**（见 references/space-and-missing-subtitle.md §1.1）');
  if (!r.json || r.json.code !== 0) {
    const c = r.json && r.json.code;
    const msg = String((r.json && r.json.message) || '').trim();
    const hint = c === -403 ? '（缺 WBI 签名）' : c === -352 ? '（风控，或签名与 cookie 都缺）' : '';
    throw new BiliError('获取 UP 投稿列表失败：code=' + c + (msg ? ' ' + msg : '') + ' ' + hint);
  }
  const data = r.json.data || {};
  const page = data.page || {};
  const list = ((data.list && data.list.vlist) || []).map((v) => ({
    bvid: v.bvid,
    title: cleanTitle(v.title),
    created: v.created ? new Date(v.created * 1000).toISOString() : null,
    length: v.length,
    play: v.play,
    danmaku: v.video_review,
    comment: v.comment,
    aid: v.aid,
    description: v.description,
    url: 'https://www.bilibili.com/video/' + v.bvid,
    meta: v.meta ? { id: v.meta.id, title: v.meta.title, intro: v.meta.intro, ep_count: v.meta.ep_count } : null,
  }));
  return { page: { pn: page.pn, ps: page.ps, count: page.count }, list: list };
}

/* ---------------- 输出 ---------------- */
function printJson(o) { process.stdout.write(JSON.stringify(o, null, 2) + '\n'); }
function log() { if (flag('quiet', false) !== true) console.error.apply(console, arguments); }

/* ---------------- 主流程 ---------------- */
async function main() {
  if (!cmd || cmd === 'help' || flags.help) {
    console.log('bili.mjs 子命令：watch | info | subtitle | comments | search | hot | rank | weekly | space | cover | download | cookie');
    console.log('例如：node bili.mjs watch BV1MfYez2E2J');
    return;
  }
  if (cmd === 'cookie') { printJson({ hasCookie: hasCookie(), sessLen: COOKIE.sess.length, dede: COOKIE.dede || null, source: process.env.BILI_SESSDATA ? 'env:BILI_SESSDATA' : fs.existsSync(path.join(HERE, 'bili_cookie.txt')) ? 'bili_cookie.txt' : 'none' }); return; }
  if (cmd === 'search') {
    const kw = positional.join(' ') || flag('keyword', '');
    if (!kw) throw new Error('请提供搜索关键词');
    const res = await apiSearch(kw, intFlag('page', 1), intFlag('limit', 20), flag('order', ''));
    printJson({ keyword: kw, count: res.length, results: res });
    return;
  }
  if (cmd === 'hot') { const res = await apiPopular(intFlag('limit', 20)); printJson({ count: res.length, list: res }); return; }
  if (cmd === 'rank') { const res = await apiRanking(flag('rid', '0'), intFlag('limit', 30), flag('type', 'all')); printJson({ count: res.length, type: flag('type', 'all'), list: res }); return; }
  if (cmd === 'space') {
    if (!target) throw new Error('请提供 UP 主 mid 或空间 URL，例如：node bili.mjs space 2796549');
    const mid = parseMid(target);
    if (!hasCookie()) log('⚠️ 未检测到登录 cookie：space 接口不带 cookie 会返回 HTTP 412（见 references/space-and-missing-subtitle.md §1.1）。');
    const all = flags.all === true;
    const ps = Math.max(1, Math.min(intFlag('size', all ? 30 : intFlag('limit', 30)), 50));
    const order = String(flag('order', 'pubdate'));
    const startPage = intFlag('page', 1);
    const maxPages = Math.max(1, intFlag('max-pages', 20));
    const cap = intFlag('limit', 0);
    let pn = startPage, list = [], count = 0, pages = 0;
    for (;;) {
      const one = await apiSpace(mid, ps, pn, order);
      count = one.page.count || count;
      list = list.concat(one.list);
      pages++;
      if (cap > 0 && list.length >= cap) break;
      if (!all) break;
      if (pages >= maxPages) break;
      if (!one.list.length || list.length >= count) break;
      pn++;
    }
    if (cap > 0) list = list.slice(0, cap);
    log('UP ' + mid + '：共 ' + count + ' 条投稿，本次取回 ' + list.length + ' 条（' + pages + ' 页）');
    printJson({ mid: mid, page: { start: startPage, ps: ps, count: count }, fetched: list.length, pages: pages, order: order, list: list });
    return;
  }
  if (cmd === 'weekly') {
    const number = flag('number', '');
    if (number) {
      const r = await api('https://api.bilibili.com/x/web-interface/popular/series/one?number=' + number);
      if (!r.json || r.json.code !== 0) throw new BiliError('获取每周必看第 ' + number + ' 期失败：code=' + (r.json && r.json.code) + '（-404 表示该期不存在）');
      const data = r.json.data || {};
      const cfg = data.config || {};
      printJson({ number: cfg.number, subject: cfg.subject, name: cfg.name, period: cfg.stime + ' ~ ' + cfg.etime, list: (data.list || []).map((v) => ({ bvid: v.bvid, title: cleanTitle(v.title), owner: v.owner && v.owner.name, view: v.stat && v.stat.view, url: 'https://www.bilibili.com/video/' + v.bvid })) });
      return;
    }
    const r = await api('https://api.bilibili.com/x/web-interface/popular/series/list');
    if (!r.json || r.json.code !== 0) throw new BiliError('获取每周必看列表失败：code=' + (r.json && r.json.code));
    printJson({ list: ((r.json.data && r.json.data.list) || []).map((x) => ({ number: x.number, subject: x.subject, name: x.name, status: x.status })) });
    return;
  }

  const t = parseTarget(target);

  if (cmd === 'download') {
    const part = Number(flag('part', 0)) || 0;
    const out = flags.mp4
      ? await apiDownloadMp4(t, flag('qn', '64'), flag('out', ''), part)
      : await apiDownload(t, flag('qn', '80'), flag('out', ''), Boolean(flags['audio-only']), part);
    printJson(out);
    return;
  }
  const { info, raw } = await apiInfo(t);
  if (cmd === 'info') { const sub = await apiSubtitles(info.bvid, info.cid); info.subtitles = sub.tracks.map((x) => ({ lan: x.lan, lan_doc: x.lan_doc, ai: String(x.lan || '').startsWith('ai'), ai_status: x.ai_status, ai_type: x.ai_type })); info.need_login_subtitle = sub.needLogin; printJson(info); return; }
  if (cmd === 'cover') {
    const outDir = flag('out', process.cwd());
    fs.mkdirSync(outDir, { recursive: true });
    const file = path.join(outDir, info.bvid + '-cover.jpg');
    await throttle();
    const r = await fetch(info.pic, { headers: { 'User-Agent': UA, Referer: REFERER } });
    if (r.status !== 200) throw new BiliError('封面下载失败 http ' + r.status);
    const buf = Buffer.from(await r.arrayBuffer());
    fs.writeFileSync(file, buf);
    log('封面已保存：' + file + '（' + buf.length + ' 字节）');
    printJson({ bvid: info.bvid, pic: info.pic, file: file, bytes: buf.length });
    return;
  }
  if (cmd === 'subtitle') {
    const sub = await apiSubtitles(info.bvid, info.cid);
    const track = pickTrack(sub.tracks, flag('lang', ''));
    if (!track) throw new BiliError(sub.needLogin && !hasCookie() ? '未登录无法获取字幕：请先配置 SESSDATA（见 references/cookie.md）' : '该视频没有字幕轨道');
    const body = await fetchSubtitleJson(track.subtitle_url);
    const format = String(flag('format', 'txt')).toLowerCase();
    const dir = flag('out', process.cwd());
    fs.mkdirSync(dir, { recursive: true });
    const base = path.join(dir, info.bvid + '-' + track.lan);
    const files = [];
    if (format === 'json') { fs.writeFileSync(base + '.json', JSON.stringify({ bvid: info.bvid, title: info.title, lan: track.lan, lan_doc: track.lan_doc, lines: body }, null, 2)); files.push(base + '.json'); }
    else if (format === 'srt') { fs.writeFileSync(base + '.srt', toSrt(body)); files.push(base + '.srt'); }
    else { fs.writeFileSync(base + '.txt', body.map((x) => x.content).join('\n')); files.push(base + '.txt'); }
    log('字幕轨道：' + track.lan + '（' + track.lan_doc + '）共 ' + body.length + ' 行 → ' + files.join(', '));
    printJson({ bvid: info.bvid, title: info.title, lan: track.lan, lan_doc: track.lan_doc, lines: body.length, files: files });
    return;
  }
  if (cmd === 'comments') {
    const limit = intFlag('limit', 20);
    const out = await apiComments(t, limit, intFlag('replies', 0), intFlag('replies', 0) > 0);
    printJson(out);
    return;
  }
  if (cmd === 'watch') {
    const sub = await apiSubtitles(info.bvid, info.cid);
    info.subtitles = sub.tracks.map((x) => ({ lan: x.lan, lan_doc: x.lan_doc, ai: String(x.lan || '').startsWith('ai') }));
    info.need_login_subtitle = sub.needLogin;
    const dir = flag('out', path.join(process.cwd(), info.bvid));
    fs.mkdirSync(dir, { recursive: true });
    const files = [];
    let subtitle = null;
    const track = pickTrack(sub.tracks, flag('lang', ''));
    if (track) { const body = await fetchSubtitleJson(track.subtitle_url); const txt = path.join(dir, info.bvid + '-' + track.lan + '.txt'); const srt = path.join(dir, info.bvid + '-' + track.lan + '.srt'); fs.writeFileSync(txt, body.map((x) => x.content).join('\n')); fs.writeFileSync(srt, toSrt(body)); files.push(txt, srt); subtitle = { lan: track.lan, lan_doc: track.lan_doc, lines: body.length, textFile: txt, srtFile: srt }; }
    const cm = await apiComments(t, intFlag('limit', 20), intFlag('replies', 5), true);
    const jsonFile = path.join(dir, info.bvid + '.json');
    const bundle = { video: info, subtitle: subtitle, comments: cm.comments, fetchedAt: new Date().toISOString() };
    fs.writeFileSync(jsonFile, JSON.stringify(bundle, null, 2));
    files.push(jsonFile);
    log('=== ' + info.title + ' ===');
    log('UP：' + info.owner.name + ' | 时长 ' + info.duration_text + ' | 播放 ' + info.stat.view + ' | 点赞 ' + info.stat.like + ' | 评论 ' + info.stat.reply);
    log('字幕：' + (subtitle ? subtitle.lan_doc + '（' + subtitle.lines + ' 行）' : '无'));
    log('热门评论：' + cm.comments.length + ' 条（含二级 ' + cm.comments.reduce((n, c) => n + c.replies.length, 0) + ' 条）');
    printJson({ bvid: info.bvid, title: info.title, owner: info.owner.name, duration: info.duration_text, subtitle: subtitle, commentCount: cm.comments.length, files: files });
    return;
  }
  throw new Error('未知子命令：' + cmd + '（可用：watch | info | subtitle | comments | search | hot | rank | weekly | space | cover | download | cookie）');
}

main().catch((e) => { console.error('[错误] ' + e.message); process.exit(1); });
