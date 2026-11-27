#!/usr/bin/env python3
"""梅花易数 起卦器：把「所见所闻」换算成 上卦 / 下卦 / 动爻。

全部规则出自 references/corpus/meihua/raw/卷一.txt：
  L43 卦以八除   L46 爻以六除   L55 年月日時起例   L57 物數占例
  L60 聲音占例   L63 字占       L66 一字至十一字占
  L89 丈尺占     L92 尺寸占     L124 物卦起例（端法後天）

口径要点（原文强制，不得自行放宽）：
  · 卦以八除：餘 0 作 8（坤）。「如得八數整，即坤卦，更不必除也。」
  · 爻以六除：餘 0 作 6（上爻）。原文只說「如不滿六，止用此數為動爻」，
    餘 0 無明文，作上爻是通行推定；腳本在輸出中標明。
  · 年月日時起例：上卦 = 年月日之和，下卦 = 年月日時之和，動爻 = 年月日時之和。
  · 端法後天：上卦 = 物卦數，下卦 = 方位卦數，動爻 = 物數 + 方數 + 時數。

用法：
  python qigua.py time --year-zhi 午 --month 3 --day 15 --hour-zhi 酉
  python qigua.py count --count 5 --hour-zhi 酉
  python qigua.py chars --text 今日動靜如何
  python qigua.py zhangchi --zhang 1 --chi 5
  python qigua.py chuncun --chi 1 --cun 5 --hour-zhi 酉
  python qigua.py duanfa --wu-xiang 馬 --fang-wei 南 --hour-zhi 酉
  python qigua.py numbers --up 3 --low 5 --dong 2
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paipan import GUA_NUM, NUM_GUA, GUA_BIN, paipan  # noqa: E402

ZHI_NUM = {z: i + 1 for i, z in enumerate(
    ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"])}

# 后天八卦方位 -> 卦（卷一 L145「離南坎北，震東兌西」+ 巽東南 艮東北 乾西北 坤西南）
FANGWEI_GUA = {"南": "離", "北": "坎", "東": "震", "西": "兌",
               "東南": "巽", "東北": "艮", "西北": "乾", "西南": "坤",
               "上": "離", "下": "坎",
               # 原文占例有直接说「往巽方」「鳴于乾方」的，方位已落成卦名，
               # 此时方位名与卦名同义，按卦名直取（卷一 L177、L190、L195）。
               "乾": "乾", "兌": "兌", "離": "離", "震": "震",
               "巽": "巽", "坎": "坎", "艮": "艮", "坤": "坤"}

# 物之卦属（卷一 L127-142 八卦萬物屬類简表的可判定子集；完整表见 references/knowledge/）
WU_GUA = {
    "馬": "乾", "天": "乾", "父": "乾", "老人": "乾", "官": "乾", "頭": "乾",
    "金": "乾", "玉": "乾", "圓物": "乾", "冠": "乾", "鏡": "乾",
    "羊": "兌", "澤": "兌", "少女": "兌", "口": "兌", "金屬": "兌",
    "雉": "離", "火": "離", "日": "離", "中女": "離", "目": "離", "文書": "離",
    "龍": "震", "雷": "震", "長男": "震", "足": "震", "竹": "震", "木": "震",
    "雞": "巽", "風": "巽", "長女": "巽", "股": "巽", "繩": "巽",
    "豕": "坎", "水": "坎", "雨": "坎", "中男": "坎", "耳": "坎", "酒": "坎",
    "狗": "艮", "山": "艮", "少男": "艮", "手": "艮", "土": "艮", "石": "艮",
    "牛": "坤", "地": "坤", "母": "坤", "腹": "坤", "布": "坤", "方物": "坤",
    # 占例里按物之形质取象的（卷一 L195 槁木為離、L177 老人屬乾、L182 少年屬艮）
    "枯木": "離", "槁木": "離", "枯枝": "離", "少年": "艮", "少女": "兌",
    "老人": "乾", "老婦": "坤", "長男": "震", "中男": "坎", "長女": "巽",
}

# 平上去入（卷一 L73：平聲為一數，上聲為二數，去聲為三數，入聲為四數）
# 只收占例与常用字里能确证的调类；未见字按平声 1 计并在输出中标注，避免臆断。
TONE_TABLE = {
    "今": 1, "日": 4, "動": 3, "靜": 3, "如": 1, "何": 1,
    "天": 1, "地": 3, "人": 1, "山": 1, "水": 2, "風": 1, "雷": 1, "火": 2,
    "春": 1, "夏": 3, "秋": 1, "冬": 1, "年": 1, "月": 4, "時": 1,
    "來": 1, "去": 3, "生": 1, "死": 2, "吉": 4, "凶": 1, "成": 1, "敗": 3,
    "有": 2, "無": 1, "得": 4, "失": 4, "多": 1, "少": 2, "大": 3, "小": 2,
}
TONE_NUM = {"平": 1, "上": 2, "去": 3, "入": 4}


def tone_value(ch):
    """返回 (数值, 是否查得)。未见字按平声 1 计，调用方须标注。"""
    if ch in TONE_TABLE:
        return TONE_TABLE[ch], True
    return 1, False


def num_to_gua(n):
    """卦以八除：餘 0 作 8（坤）。n 可为 0 或负，按模 8 归位。"""
    r = n % 8
    return NUM_GUA[8 if r == 0 else r]


def num_to_dong(n):
    """爻以六除：餘 0 作 6（上爻）。"""
    r = n % 6
    return 6 if r == 0 else r


def chars_split(count):
    """字占分卦（卷一 L63 / L66/L67-87）：返回 (上卦字数, 下卦字数)。

    原文：字數停勻則平分；不勻則少一字為上卦、多一字為下卦。
    奇数字的具体分配另有专条（三字一上二下、五字二上三下、七字三上四下、
    九字四上五下），恰与「少者在上」一致，故统一按此式。
    """
    if count <= 0:
        raise ValueError("字数必须为正")
    up = count // 2          # 少者在上：3 字 → 1 上 2 下，5 字 → 2 上 3 下
    low = count - up
    return up, low


def qigua_time(year_zhi, month, day, hour_zhi, extra=0, extra_label="附加數"):
    """年月日時起例。extra 为卷二 L353 起卦加數例的「加姓畫數」（或加名、加聲音）。"""
    y = ZHI_NUM[year_zhi]
    h = ZHI_NUM[hour_zhi]
    base = y + month + day
    up_n = base + extra
    low_n = up_n + h
    extra_txt = ""
    if extra:
        extra_txt = "；加%s%d" % (extra_label, extra)
    return _pack(up_n, low_n, low_n, "年月日時起例",
                 "上卦=年%s(%d)+月%d+日%d=%d%s；下卦=再加%s時(%d)=%d；動爻同下卦總數"
                 % (year_zhi, y, month, day, base, extra_txt, hour_zhi, h, low_n))


def qigua_count(count, hour_zhi):
    h = ZHI_NUM[hour_zhi]
    return _pack(count, count + h, count + h, "物數占例/聲音占例",
                 "上卦=物數%d；下卦=物數+%s時(%d)=%d；動爻同下卦總數"
                 % (count, hour_zhi, h, count + h))


def qigua_count2(shang, xia, hour_zhi):
    """聲音占（兩次聲數各起一卦，卷一 L60 / L158 鄰夜扣門例）。

    上卦用第一次聲數，下卦用第二次聲數，動爻 = 兩數之和再加時數。
    """
    h = ZHI_NUM[hour_zhi]
    total = shang + xia + h
    return _pack(shang, xia, total, "聲音占（兩數各起一卦）",
                 "上卦=首聲%d；下卦=次聲%d；動爻=%d+%d+%s時(%d)=%d"
                 % (shang, xia, shang, xia, hour_zhi, h, total))


def qigua_chars(text, split=None, tones=None):
    """字占。三种口径，按原文卷一 L63 / L66-L87：

    · 按字数（默认）：字数停匀则平分，不匀则少者在上。
    · 按字数并指定上卦取几字（split）：用于三字一上二下、五字二上三下等专条。
    · 按平上去入（tones，如 "平入去 去平平"）：四字以上以平仄代筆畫，平1上2去3入4。
    """
    s = text.replace(" ", "").strip()
    n = len(s)
    if n <= 0:
        raise ValueError("字数必须为正")
    if tones:
        vals, unknown = [], []
        for ch in s:
            v, ok = tone_value(ch)
            vals.append(v)
            if not ok:
                unknown.append(ch)
        cut = split if split else chars_split(n)[0]
        up_n = sum(vals[:cut])
        low_n = sum(vals[cut:])
        warn = ""
        if unknown:
            warn = "；未见字按平声计：%s" % "、".join(unknown)
        return _pack(up_n, low_n, up_n + low_n, "字占（平上去入）",
                     "共%d字，平1上2去3入4：上卦取%d字=%d；下卦取%d字=%d；動爻合%d%s"
                     % (n, cut, up_n, n - cut, low_n, up_n + low_n, warn))
    if split:
        up_n, low_n = split, n - split
    else:
        up_n, low_n = chars_split(n)
    return _pack(up_n, low_n, up_n + low_n, "字占/一字至十一字占",
                 "共%d字，上卦取%d字、下卦取%d字；動爻合二卦總數%d"
                 % (n, up_n, low_n, up_n + low_n))


def qigua_zihua(shang, xia, hour_zhi=None):
    """字畫占（西林寺牌額占）：以字的筆畫數起卦，不加時；加時則並加時數取動爻。"""
    up_n, low_n = shang, xia
    dong_n = up_n + low_n
    trace = "上字%d畫→上卦；下字%d畫→下卦；動爻合%d" % (shang, xia, dong_n)
    if hour_zhi:
        dong_n += ZHI_NUM[hour_zhi]
        trace += "；加%s時(%d)=%d" % (hour_zhi, ZHI_NUM[hour_zhi], dong_n)
    else:
        trace += "（不加時，卷一 L168 西林寺例）"
    return _pack(up_n, low_n, dong_n, "字畫占", trace)


def qigua_zhangchi(zhang, chi):
    return _pack(zhang, chi, zhang + chi, "丈尺占",
                 "上卦=丈%d；下卦=尺%d；動爻合丈尺之數%d（寸數不用）"
                 % (zhang, chi, zhang + chi))


def qigua_chuncun(chi, cun, hour_zhi):
    h = ZHI_NUM[hour_zhi]
    return _pack(chi, cun, chi + cun + h, "尺寸占",
                 "上卦=尺%d；下卦=寸%d；動爻合尺寸之數加%s時(%d)=%d（分數不用）"
                 % (chi, cun, hour_zhi, h, chi + cun + h))


def qigua_duanfa(wu_xiang, fang_wei, hour_zhi):
    if wu_xiang not in WU_GUA:
        raise ValueError("未知物象 %r；可用的有：%s" % (wu_xiang, "、".join(WU_GUA)))
    if fang_wei not in FANGWEI_GUA:
        raise ValueError("未知方位 %r；可用：%s" % (fang_wei, "、".join(FANGWEI_GUA)))
    wu_gua = WU_GUA[wu_xiang]
    fang_gua = FANGWEI_GUA[fang_wei]
    h = ZHI_NUM[hour_zhi]
    up_n = GUA_NUM[wu_gua]
    low_n = GUA_NUM[fang_gua]
    total = up_n + low_n + h
    res = {
        "起卦法": "物卦起例（端法後天）",
        "推演": "物「%s」屬%s(%d)；方位「%s」屬%s(%d)；加%s時(%d)；總數%d"
                % (wu_xiang, wu_gua, up_n, fang_wei, fang_gua, low_n, hour_zhi, h, total),
        "上卦": wu_gua, "下卦": fang_gua, "動爻": num_to_dong(total),
        "總數": total,
    }
    res["排盤"] = paipan(wu_gua, fang_gua, res["動爻"])
    return res


def qigua_numbers(up, low, dong):
    return _pack(up, low, dong, "報數起卦", "上數%d、下數%d、動數%d" % (up, low, dong))


def _pack(up_n, low_n, dong_n, method, trace):
    up = num_to_gua(up_n)
    low = num_to_gua(low_n)
    dong = num_to_dong(dong_n)
    return {
        "起卦法": method,
        "推演": trace,
        "上卦數": up_n, "下卦數": low_n, "動爻數": dong_n,
        "上卦": up, "下卦": low,
        "餘數": {"上卦": up_n % 8 or 8, "下卦": low_n % 8 or 8, "動爻": dong_n % 6 or 6},
        "動爻": dong,
        "排盤": paipan(up, low, dong),
    }


def _zhi(value, label):
    """校验十二支并返回其数；错误信息可读（不抛 KeyError）。"""
    if value not in ZHI_NUM:
        raise ValueError("%s须为十二支之一（子丑寅卯辰巳午未申酉戌亥），收到 %r"
                         % (label, value))
    return ZHI_NUM[value]


def _positive(value, label):
    if value is None or value <= 0:
        raise ValueError("%s必须为正整数，收到 %r" % (label, value))
    return value


def validate_args(a):
    """入口统一校验：范围不合法直接报错，绝不静默取模成有效卦。"""
    if a.cmd == "time":
        _zhi(a.year_zhi, "年支")
        _zhi(a.hour_zhi, "時支")
        if not 1 <= a.month <= 12:
            raise ValueError("月须在 1—12 之间（正月一數…十二月十二數），收到 %d" % a.month)
        if not 1 <= a.day <= 30:
            raise ValueError("日须在 1—30 之间（初一一數…三十日三十數），收到 %d" % a.day)
        if a.extra < 0:
            raise ValueError("附加數不能为负，收到 %d" % a.extra)
    elif a.cmd == "count":
        _positive(a.count, "物數")
        _zhi(a.hour_zhi, "時支")
    elif a.cmd == "sound":
        _positive(a.shang, "首聲數")
        _positive(a.xia, "次聲數")
        _zhi(a.hour_zhi, "時支")
    elif a.cmd == "chars":
        n = len(a.text.replace(" ", "").strip())
        if n <= 0:
            raise ValueError("字数必须为正")
        if a.split is not None and not 1 <= a.split < n:
            raise ValueError("--split 须在 1—%d 之间（上卦取前幾字，下卦取其餘），收到 %d"
                             % (n - 1, a.split))
    elif a.cmd == "zihua":
        _positive(a.shang, "上字筆畫數")
        _positive(a.xia, "下字筆畫數")
        if a.hour_zhi:
            _zhi(a.hour_zhi, "時支")
    elif a.cmd == "zhangchi":
        if a.zhang < 0 or a.chi < 0 or (a.zhang == 0 and a.chi == 0):
            raise ValueError("丈、尺須为非负且不得同時为 0，收到 丈%d 尺%d" % (a.zhang, a.chi))
    elif a.cmd == "chuncun":
        if a.chi < 0 or a.cun < 0 or (a.chi == 0 and a.cun == 0):
            raise ValueError("尺、寸須为非负且不得同時为 0，收到 尺%d 寸%d" % (a.chi, a.cun))
        _zhi(a.hour_zhi, "時支")
    elif a.cmd == "duanfa":
        _zhi(a.hour_zhi, "時支")
    elif a.cmd == "numbers":
        _positive(a.up, "上數")
        _positive(a.low, "下數")
        if not 1 <= a.dong <= 6:
            raise ValueError("動數须在 1—6 之间，收到 %d" % a.dong)


def render(res):
    p = res["排盤"]
    b = p["本卦"]
    out = [
        "起卦法 %s" % res["起卦法"],
        "推演   %s" % res["推演"],
        "得卦   %s上%s下 → %s（第%d卦）" % (b["upper"], b["lower"], b["name"], b["seq"]),
        "動爻   第%d爻 %s" % (p["動爻"], p["動爻題"]),
        "體用   體 %s(%s) / 用 %s(%s) → %s"
        % (p["體卦"], p["體五行"], p["用卦"], p["用五行"], p["體用關係"]),
        "互卦   %s（體之互 %s，用之互 %s）" % (p["互卦"]["name"], p["互卦"]["體之互"], p["互卦"]["用之互"]),
        "變卦   %s（對體：%s）" % (p["變卦"]["name"], p["變卦與體"]),
    ]
    if res.get("餘數", {}).get("動爻") == 6:
        out.append("註     動爻餘 0：原文只說「不滿六止用此數」，餘 0 作上爻屬通行推定")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="梅花易数 起卦器")
    ap.add_argument("--json", action="store_true", help="输出 JSON（可放在子命令前或後）")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
                        help="输出 JSON（可放在子命令前或後）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("time", parents=[common], help="年月日時起例")
    s.add_argument("--year-zhi", required=True)
    s.add_argument("--month", type=int, required=True)
    s.add_argument("--day", type=int, required=True)
    s.add_argument("--hour-zhi", required=True)
    s.add_argument("--extra", type=int, default=0,
                   help="起卦加數例的附加數（姓畫、名畫或聲音數）")
    s.add_argument("--extra-label", default="附加數")

    s = sub.add_parser("count", parents=[common], help="物數占")
    s.add_argument("--count", type=int, required=True)
    s.add_argument("--hour-zhi", required=True)

    s = sub.add_parser("sound", parents=[common], help="聲音占（兩次聲數各起一卦）")
    s.add_argument("--shang", type=int, required=True, help="首聲數")
    s.add_argument("--xia", type=int, required=True, help="次聲數")
    s.add_argument("--hour-zhi", required=True)

    s = sub.add_parser("chars", parents=[common], help="字占")
    s.add_argument("--text", required=True)
    s.add_argument("--split", type=int, default=None,
                   help="上卦取前幾字（不给则按字数平分、少者在上）")
    s.add_argument("--tones", action="store_true",
                   help="按平上去入取数（平1上2去3入4），四字以上用")

    s = sub.add_parser("zihua", parents=[common], help="字畫占（不加時）")
    s.add_argument("--shang", type=int, required=True, help="上字笔画数")
    s.add_argument("--xia", type=int, required=True, help="下字笔画数")
    s.add_argument("--hour-zhi", default=None)

    s = sub.add_parser("zhangchi", parents=[common], help="丈尺占")
    s.add_argument("--zhang", type=int, required=True)
    s.add_argument("--chi", type=int, required=True)

    s = sub.add_parser("chuncun", parents=[common], help="尺寸占")
    s.add_argument("--chi", type=int, required=True)
    s.add_argument("--cun", type=int, required=True)
    s.add_argument("--hour-zhi", required=True)

    s = sub.add_parser("duanfa", parents=[common], help="物卦起例（端法後天）")
    s.add_argument("--wu-xiang", required=True)
    s.add_argument("--fang-wei", required=True)
    s.add_argument("--hour-zhi", required=True)

    s = sub.add_parser("numbers", parents=[common], help="報數起卦")
    s.add_argument("--up", type=int, required=True)
    s.add_argument("--low", type=int, required=True)
    s.add_argument("--dong", type=int, required=True)

    args = ap.parse_args(argv)

    try:
        validate_args(args)
        if args.cmd == "time":
            res = qigua_time(args.year_zhi, args.month, args.day, args.hour_zhi,
                             extra=args.extra, extra_label=args.extra_label)
        elif args.cmd == "sound":
            res = qigua_count2(args.shang, args.xia, args.hour_zhi)
        elif args.cmd == "zihua":
            res = qigua_zihua(args.shang, args.xia, args.hour_zhi)
        elif args.cmd == "count":
            res = qigua_count(args.count, args.hour_zhi)
        elif args.cmd == "chars":
            res = qigua_chars(args.text, split=args.split, tones=args.tones)
        elif args.cmd == "zhangchi":
            res = qigua_zhangchi(args.zhang, args.chi)
        elif args.cmd == "chuncun":
            res = qigua_chuncun(args.chi, args.cun, args.hour_zhi)
        elif args.cmd == "duanfa":
            res = qigua_duanfa(args.wu_xiang, args.fang_wei, args.hour_zhi)
        else:
            res = qigua_numbers(args.up, args.low, args.dong)
    except (ValueError, LookupError) as exc:
        msg = str(exc)
        print("错误: " + msg, file=sys.stderr)
        if args.json:
            print(json.dumps({"ok": False, "错误": msg}, ensure_ascii=False, indent=2))
        return 2

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render(res))
        if args.cmd == "time":
            print()
            print("下一步：把上卦 %s、下卦 %s、動爻 %d 與自己手算的結果一併交給"
                  " verify.py 三方对账，退出码 0 才能断卦。" % (
                      res["上卦"], res["下卦"], res["動爻"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
