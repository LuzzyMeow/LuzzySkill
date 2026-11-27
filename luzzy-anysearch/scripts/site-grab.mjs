#!/usr/bin/env node
/**
 * site-grab.mjs —— 把「VitePress 类文档站」整站抓成 Markdown（零依赖）
 *
 * 用途：B站视频没有字幕时，用视频简介里的文档站兜底（见 references/space-and-missing-subtitle.md §3）。
 *
 * 用法：
 *   node scripts/site-grab.mjs https://vrclearn.gamemode1.com/ --out <目录>
 *   node scripts/site-grab.mjs <站点根 或 sitemap.xml 的完整 URL> --out <目录> [--filter <正则>] [--delay 1200] [--max 0]
 *
 * 流程：robots.txt → Sitemap → 逐页 GET（串行 + 间隔）→ 截取 <main>…</main> → html2text → 写 .md + _index.json
 * 只读 GET、串行、默认间隔 1200ms、带浏览器 UA；请遵守目标站 robots.txt 与访问频率。
 */
import fs from 'node:fs';
import path from 'node:path';

const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';

const argv = process.argv.slice(2);
const positional = [];
const flags = {};
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a.startsWith('--')) {
    const k = a.slice(2);
    const next = argv[i + 1];
    if (next === undefined || next.startsWith('--')) flags[k] = true;
    else { flags[k] = next; i++; }
  } else positional.push(a);
}
const flag = (n, dflt) => (flags[n] === undefined ? dflt : flags[n]);
const entry = positional[0];
if (!entry) {
  console.error('用法：node scripts/site-grab.mjs <站点根 或 sitemap 完整 URL> --out <目录> [--filter 正则] [--delay 1200] [--max 0]');
  process.exit(2);
}
const OUT = path.resolve(String(flag('out', './site-grab-out')));
const DELAY = Math.max(300, Number(flag('delay', 1200)) || 1200);
const MAX = Number(flag('max', 0)) || 0;
const FILTER = flags.filter ? new RegExp(String(flags.filter)) : null;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let lastAt = 0;
async function get(url) {
  const wait = lastAt + DELAY - Date.now();
  if (wait > 0) await sleep(wait);
  lastAt = Date.now();
  const res = await fetch(url, { headers: { 'User-Agent': UA, Accept: 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8', 'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8' }, redirect: 'follow' });
  return { status: res.status, url: res.url, text: await res.text() };
}

const decode = (s) => String(s)
  .replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&apos;/g, "'").replace(/&mdash;/g, '—')
  .replace(/&amp;/g, '&')
  .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
  .replace(/&#x([0-9a-fA-F]+);/g, (_, n) => String.fromCodePoint(parseInt(n, 16)))
  .replace(/[\u200b-\u200f\ufeff]/g, '');

/** 极轻量 html → markdown：够用于文档站正文 */
function html2text(html) {
  let h = String(html);
  h = h.replace(/<script[\s\S]*?<\/script>/gi, '').replace(/<style[\s\S]*?<\/style>/gi, '');
  h = h.replace(/<pre[^>]*>([\s\S]*?)<\/pre>/gi, (_, code) => '\n\n\u0060\u0060\u0060\n' + decode(code.replace(/<[^>]+>/g, '')).trim() + '\n\u0060\u0060\u0060\n\n');
  h = h.replace(/<code[^>]*>([\s\S]*?)<\/code>/gi, (_, c) => '\u0060' + decode(c.replace(/<[^>]+>/g, '')).trim() + '\u0060');
  h = h.replace(/<(strong|b)[^>]*>([\s\S]*?)<\/\1>/gi, (_, __, t) => '**' + decode(t.replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim() + '**');
  h = h.replace(/<table[^>]*>([\s\S]*?)<\/table>/gi, (_, tbl) => {
    const rows = [...tbl.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/gi)].map((m) =>
      [...m[1].matchAll(/<t[dh][^>]*>([\s\S]*?)<\/t[dh]>/gi)].map((c) => decode(c[1].replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim()));
    if (!rows.length) return '\n';
    const w = Math.max(...rows.map((r) => r.length));
    const line = (cells) => '| ' + cells.concat(Array(w - cells.length).fill('')).join(' | ') + ' |';
    return '\n\n' + line(rows[0]) + '\n' + line(Array(w).fill('---')) + '\n' + rows.slice(1).map(line).join('\n') + '\n\n';
  });
  h = h.replace(/<h([1-6])[^>]*>([\s\S]*?)<\/h\1>/gi, (_, n, t) => '\n\n' + '#'.repeat(Number(n)) + ' ' + decode(t.replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim() + '\n\n');
  h = h.replace(/<li[^>]*>([\s\S]*?)<\/li>/gi, (_, t) => '\n- ' + decode(t.replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim());
  h = h.replace(/<img[^>]*alt=["']([^"']*)["'][^>]*>/gi, (_, alt) => '\n[图片: ' + decode(alt).trim() + ']\n');
  h = h.replace(/<br\s*\/?>/gi, '\n');
  h = h.replace(/<\/(p|div|section|article|ul|ol|blockquote|tr|h[1-6])>/gi, '\n');
  h = h.replace(/<[^>]+>/g, '');
  h = decode(h);
  return h.split(/\r?\n/).map((l) => l.replace(/[ \t]+/g, ' ').trim()).filter((l, i, arr) => l || (arr[i - 1] || '').trim()).join('\n').replace(/\n{3,}/g, '\n\n').trim();
}

function pickMain(html) {
  const m = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i);
  if (m && m[1].trim().length > 80) return m[1];
  const cands = [...html.matchAll(/<(article|div)[^>]*(?:id|class)=["'][^"']*(?:vp-doc|markdown-body|article|content|post)[^"']*["'][^>]*>([\s\S]*?)<\/\1>/gi)]
    .map((x) => x[2]).sort((a, b) => b.length - a.length);
  if (cands[0] && cands[0].trim().length > 80) return cands[0];
  return html;
}

const slugify = (u) => {
  const p = new URL(u).pathname.replace(/\/+$/, '');
  const segs = p.split('/').filter(Boolean);
  return (segs.length ? segs.join('__') : '_root').replace(/[^0-9A-Za-z._\u4e00-\u9fa5-]+/g, '-');
};

async function discoverSitemaps(startUrl) {
  const origin = new URL(startUrl).origin;
  const found = [];
  if (/sitemap[^/]*\.xml/i.test(startUrl)) found.push(startUrl);
  if (!found.length) {
    try {
      const r = await get(origin + '/robots.txt');
      for (const line of r.text.split(/\r?\n/)) {
        const m = line.match(/^\s*sitemap:\s*(\S+)/i);
        if (m) found.push(m[1]);
      }
    } catch (e) { console.error('robots.txt 读取失败：' + e.message); }
  }
  if (!found.length) found.push(origin + '/sitemap.xml');
  const urls = [];
  for (const sm of found) {
    const r = await get(sm);
    if (r.status !== 200) { console.error('sitemap 不可用 (' + r.status + ')：' + sm); continue; }
    for (const m of r.text.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/gi)) urls.push(decode(m[1]));
  }
  return [...new Set(urls)];
}

(async () => {
  let urls = await discoverSitemaps(entry);
  if (FILTER) urls = urls.filter((u) => FILTER.test(u));
  if (MAX > 0) urls = urls.slice(0, MAX);
  fs.mkdirSync(OUT, { recursive: true });
  console.log('发现 ' + urls.length + ' 个页面 → ' + OUT);
  const index = [];
  let ok = 0, fail = 0;
  for (const url of urls) {
    try {
      const r = await get(url);
      if (r.status !== 200) { console.error('✗ ' + r.status + ' ' + url); fail++; continue; }
      const title = (r.text.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1];
      const t = decode(String(title || '').trim()).replace(/\s+/g, ' ') || slugify(url);
      const body = html2text(pickMain(r.text));
      const slug = slugify(url);
      fs.writeFileSync(path.join(OUT, slug + '.md'), '# ' + t + '\n\n> 来源: ' + url + '\n\n' + body + '\n', 'utf8');
      const bvs = [...new Set((r.text.match(/BV[0-9A-Za-z]{10}/g) || []))];
      index.push({ slug, url, title: t, chars: body.length, bvs });
      ok++;
      console.log('✓ ' + String(body.length).padStart(5) + ' 字符  ' + slug);
    } catch (e) { console.error('✗ ' + url + ' : ' + e.message); fail++; }
  }
  fs.writeFileSync(path.join(OUT, '_index.json'), JSON.stringify({ site: entry, generatedAt: new Date().toISOString(), count: index.length, pages: index }, null, 2), 'utf8');
  const mapping = index.filter((p) => p.bvs.length).map((p) => p.bvs.join(',') + ' -> ' + p.slug);
  console.log('完成：成功 ' + ok + '，失败 ' + fail + '，索引 ' + path.join(OUT, '_index.json'));
  if (mapping.length) console.log('BV 映射：\n  ' + mapping.join('\n  '));
})();
