#!/usr/bin/env python3
"""卦象 wiki 取页：断卦前必须先读这一页，再作推理。

为什么要单列一个脚本
    解卦最容易被记忆带偏：卦辞、爻辞、彖、象都是硬证据，凭印象复述会串卦、
    漏爻、把「无咎」记成「无咎」。本脚本把《周易》该卦的维基文库原页逐行
    打印（带行号），并给出在线核对；断卦结论必须引用这里的行号，未读不得断。

用法
    python scripts/guawiki.py 革
    python scripts/guawiki.py --seq 49
    python scripts/guawiki.py 革 --fetch      # 联网抓 action=raw 与本地比对
    python scripts/guawiki.py --list
    python scripts/guawiki.py 革 --json

信源
    本地：references/corpus/zhouyi/raw/NN_卦名.txt（由维基文库 action=raw 抓取后清洗，逐字保留）
    在线：https://zh.wikisource.org/wiki/周易/<卦名>
"""

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "references" / "corpus" / "zhouyi" / "raw"
WIKI = "https://zh.wikisource.org/wiki/周易/"
API = "https://zh.wikisource.org/w/index.php"

PUNCT = "，。、；：！？「」『』（）()《》〈〉—…·．.,;:!?\"'　 \t\r\n"


def load_gua():
    return json.loads((ROOT / "assets" / "gua64.json").read_text(encoding="utf-8"))


# 简体/常见异体 → 繁体卦名（断卦闸门不能因为用户写简体就中断）
JIAN2FAN = {
    "讼": "訟", "师": "師", "谦": "謙", "随": "隨", "蛊": "蠱", "临": "臨",
    "观": "觀", "贲": "賁", "剥": "剝", "复": "復", "颐": "頤", "过": "過",
    "离": "離", "壮": "壯", "晋": "晉", "损": "損", "渐": "漸", "归": "歸",
    "丰": "豐", "涣": "渙", "节": "節", "济": "濟", "无": "無", "恒": "恆",
    "遁": "遯", "兑": "兌", "泽": "澤", "风": "風", "济": "濟",
}

# 卦象字（天澤火雷風水山地）→ 八卦名，用于「澤火革」这类写法
XIANG2GUA = {"天": "乾", "澤": "兌", "火": "離", "雷": "震",
             "風": "巽", "水": "坎", "山": "艮", "地": "坤"}


def _norm(key):
    key = key.strip().replace(" ", "")
    out = []
    for ch in key:
        if ch in JIAN2FAN:
            out.append(JIAN2FAN[ch])
        elif ch in ("无", "無"):
            out.append("无")          # 卦名作「無妄」，页内亦作「无妄」，统一到无
        else:
            out.append(ch)
    s = "".join(out)
    # 简繁混写：無妄/无妄、大過/大过 都归一
    s = s.replace("無妄", "无妄").replace("大过", "大過").replace("小过", "小過")
    return s


GUAS = ["乾", "兌", "離", "震", "巽", "坎", "艮", "坤"]


def _as_gua(ch):
    """把一个字认成八卦名：既接受「兌」，也接受卦象字「澤」。"""
    return ch if ch in GUAS else XIANG2GUA.get(ch)


def _by_updown(text, data):
    """接受「坎上離下」「水火」「澤火革」这类上下卦写法，返回对应卦。"""
    t = _norm(text)
    if "上" in t and "下" in t:
        left, rest = t.split("上", 1)
        up, low = _as_gua(left[-1:]), _as_gua(rest.split("下", 1)[0][:1])
        if up and low:
            for g in data:
                if g["upper"] == up and g["lower"] == low:
                    return g
    # 「澤火革」「水火既濟」：前两字是上下卦，其余是卦名
    if len(t) > 2:
        up, low = _as_gua(t[0]), _as_gua(t[1])
        name = t[2:]
        if up and low:
            for g in data:
                if g["name"] == name and g["upper"] == up and g["lower"] == low:
                    return g
            for g in data:
                if g["name"] == name:
                    return g
    # 「水火」→ 上水下火（无卦名时按上下卦取）
    if len(t) == 2:
        up, low = _as_gua(t[0]), _as_gua(t[1])
        if up and low:
            for g in data:
                if g["upper"] == up and g["lower"] == low:
                    return g
    return None


def find_gua(data, key):
    key = key.strip()
    if key.isdigit():
        for g in data:
            if g["seq"] == int(key):
                return g
    for g in data:
        if g["name"] == key:
            return g
    nk = _norm(key)
    for g in data:
        if g["name"] == nk:
            return g
    return _by_updown(key, data)


def page_path(g):
    return RAW / ("%02d_%s.txt" % (g["seq"], g["name"]))


def read_page(g):
    p = page_path(g)
    if not p.exists():
        return None, []
    text = p.read_text(encoding="utf-8")
    return p, text.split("\n")


def numbered(lines):
    return "\n".join("%3d│ %s" % (i + 1, ln) for i, ln in enumerate(lines))


def sections(lines):
    """按页内小标题切出 卦辭 / 六爻 / 彖 / 大象 / 小象，附行号。"""
    out = {"guaci": [], "yaos": [], "tuan": [], "xiang": [], "xiaoxiang": [], "wenyan": []}
    mode = None
    for i, ln in enumerate(lines, 1):
        s = ln.strip()
        if s.startswith("易經"):
            mode = "jing"
            continue
        if s.startswith("彖曰"):
            mode = "tuan"
            continue
        if s.startswith("象曰"):
            mode = "xiang"
            continue
        if s.startswith("文言"):
            mode = "wenyan"
            continue
        if not s or mode is None:
            continue
        if mode == "jing":
            if re.match(r"^(初|六|九|上|用)[九六二三四五]", s):
                out["yaos"].append((i, s))
            else:
                out["guaci"].append((i, s))
        elif mode == "tuan":
            out["tuan"].append((i, s))
        elif mode == "xiang":
            (out["xiaoxiang"] if len(out["xiang"]) else out["xiang"]).append((i, s))
        elif mode == "wenyan":
            out["wenyan"].append((i, s))
    return out


def clean_wikitext(t):
    # 繁简转换标记必须先剥：模板参数里常含 -{乾}- 这类花括号，会挡住模板正则
    t = re.sub(r"-\{[THA]\|[^{}]*\}-", "", t)          # 标题/隐藏/规则指令
    t = re.sub(r"-\{zh-hant:([^;}]*)[^}]*\}-", r"\1", t)
    t = re.sub(r"-\{([^{}]*)\}-", r"\1", t)
    t = re.sub(r"\{\{另\|([^|}]*)[^}]*\}\}", r"\1", t)   # 异文模板，取首见
    t = re.sub(r"\{\{\*\|[^{}]*\}\}", "", t)             # 校注模板
    # 模板可能嵌套，剥两遍
    for _ in range(2):
        t = re.sub(r"\{\{[^{}]*\}\}", "", t)
    t = re.sub(r"\[\[(?:File|Image|文件|檔案|图像):[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("'''", "").replace("''", "")
    t = re.sub(r"^[*#;:]+", "", t, flags=re.M)
    return t


def flat(t):
    """去标点空白，用于逐字比对。"""
    return "".join(ch for ch in t if ch not in PUNCT)


def fetch_online(g):
    url = API + "?" + urllib.parse.urlencode(
        {"title": "周易/" + g["name"], "action": "raw"})
    req = urllib.request.Request(url, headers={"User-Agent": "luzzy-suan-gua/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8")


def compare(local_text, online_text):
    # 本地页把校注渲染成「（一作太和）」，在线原文没有，比对前先去掉
    a = flat(re.sub(r"（[^）]{1,20}）", "", local_text))
    b = flat(clean_wikitext(online_text))
    if a == b:
        return True, "逐字一致（%d 字）" % len(a)
    n = min(len(a), len(b))
    i = next((k for k in range(n) if a[k] != b[k]), n)
    lo, hi = max(0, i - 12), i + 12
    return False, "首个差异在第 %d 字：本地「%s」／在线「%s」（本地 %d 字，在线 %d 字）" % (
        i + 1, a[lo:hi], b[lo:hi], len(a), len(b))


def main(argv=None):
    ap = argparse.ArgumentParser(description="取《周易》卦象 wiki 原页（断卦前必读）")
    ap.add_argument("gua", nargs="?", help="卦名，如 革；或卦序数字")
    ap.add_argument("--seq", type=int, help="按卦序取")
    ap.add_argument("--list", action="store_true", help="列出六十四卦与本地文件")
    ap.add_argument("--fetch", action="store_true", help="联网与维基文库比对")
    ap.add_argument("--fetch-all", action="store_true",
                    help="串行核对全部 64 卦（每次间隔 0.2s，避免触发限流）")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    data = load_gua()

    if args.fetch_all:
        bad, skipped = [], []
        for g in data:
            lines = read_page(g)[1]
            try:
                online = fetch_online(g)
                ok, msg = compare("\n".join(lines), online)
            except Exception as e:
                ok, msg = None, "联网失败：%s: %s" % (type(e).__name__, e)
            print("%2d %-3s %s" % (g["seq"], g["name"], "逐字一致" if ok else msg))
            if ok is False:
                bad.append(g["seq"])
            elif ok is None:
                skipped.append(g["seq"])
            time.sleep(0.2)
        done = len(data) - len(bad) - len(skipped)
        print("汇总：%d/%d 逐字一致；不一致 %s；未核成 %s" % (
            done, len(data), bad or "无", skipped or "无"))
        return 0 if not bad and not skipped else 1

    if args.list:
        for g in data:
            print("%2d  %-3s %s上%s下  %s" % (
                g["seq"], g["name"], g["upper"], g["lower"],
                page_path(g).relative_to(ROOT).as_posix()))
        return 0

    key = str(args.seq) if args.seq else args.gua
    if not key:
        ap.error("请给出卦名或 --seq，或用 --list 查看全部")
    g = find_gua(data, key)
    if not g:
        print("找不到卦：%s（用 --list 查看卦名）" % key)
        return 1

    p, lines = read_page(g)
    if p is None:
        print("本地缺少该卦页：%s" % page_path(g))
        return 1

    sec = sections(lines)
    out = {
        "hexagram": {"seq": g["seq"], "name": g["name"],
                     "upper": g["upper"], "lower": g["lower"]},
        "source_url": WIKI + g["name"],
        "local_path": page_path(g).relative_to(ROOT).as_posix(),
        "line_count": len(lines),
        "guaci": [{"line": i, "text": t} for i, t in sec["guaci"]],
        "yaos": [{"line": i, "text": t} for i, t in sec["yaos"]],
        "tuan": [{"line": i, "text": t} for i, t in sec["tuan"]],
        "daxiang": [{"line": i, "text": t} for i, t in sec["xiang"]],
        "xiaoxiang": [{"line": i, "text": t} for i, t in sec["xiaoxiang"]],
        "wenyan": [{"line": i, "text": t} for i, t in sec["wenyan"]],
    }

    if args.fetch:
        try:
            online = fetch_online(g)
            ok, msg = compare("\n".join(lines), online)
            out["online"] = {"ok": ok, "message": msg}
        except Exception as e:
            out["online"] = {"ok": None, "message": "联网失败（NOT_RUN）：%s: %s" % (
                type(e).__name__, e)}

    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    print("【卦象 wiki】第 %d 卦 %s（%s上%s下）" % (
        g["seq"], g["name"], g["upper"], g["lower"]))
    print("【在线页】%s" % (WIKI + g["name"]))
    print("【本地页】%s（%d 行，以下行号即引用依据）" % (
        page_path(g).relative_to(ROOT).as_posix(), len(lines)))
    print()
    print(numbered(lines))
    print()
    print("【引用清单】")
    for label, items in (("卦辭", sec["guaci"]), ("爻辭", sec["yaos"]),
                         ("彖", sec["tuan"]), ("大象", sec["xiang"]),
                         ("小象", sec["xiaoxiang"]), ("文言", sec["wenyan"])):
        for i, t in items:
            print("  L%-3d %s：%s" % (i, label, t))
    if out.get("online"):
        o = out["online"]
        print()
        print("【在线核对】%s" % o["message"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
