#!/usr/bin/env python3
"""梅花易数 与 六爻 共用的排盘核心：卦象、互卦、变卦、体用、五行生克。

口径（与 assets/gua64.json 完全一致）：
  爻序自下而上，初爻在前。binary 为 6 位字符串，1=阳 0=阴。
  下卦 = binary[0:3]，上卦 = binary[3:6]。
  乾111 兌110 離101 震100 巽011 坎010 艮001 坤000

用法：
  python paipan.py --upper 乾 --lower 震 --dong 3
  python paipan.py --upper 乾 --lower 震 --dong 3 --month-zhi 卯 --day-zhi 子
"""

import argparse
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
ASSET = SKILL_ROOT / "assets" / "gua64.json"

# 先天卦数：乾一 兌二 離三 震四 巽五 坎六 艮七 坤八
GUA_NUM = {"乾": 1, "兌": 2, "離": 3, "震": 4, "巽": 5, "坎": 6, "艮": 7, "坤": 8}
NUM_GUA = {v: k for k, v in GUA_NUM.items()}

# 八卦二进制（初爻在前）
GUA_BIN = {"乾": "111", "兌": "110", "離": "101", "震": "100",
           "巽": "011", "坎": "010", "艮": "001", "坤": "000"}
BIN_GUA = {v: k for k, v in GUA_BIN.items()}

# 八宫所属五行
GUA_WUXING = {"乾": "金", "兌": "金", "離": "火", "震": "木",
              "巽": "木", "坎": "水", "艮": "土", "坤": "土"}

# 五行生克：生我 / 我生 / 克我 / 我克
SHENG = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}

# 卦气旺衰（梅花易数 卷一 L15 / L18）
# 四季月（辰戌丑未）单独一档："四季之月坤、艮是也"（旺）、"四季之月坎是也"（衰）
WANG_MONTH = {"震": "春", "巽": "春", "離": "夏", "乾": "秋", "兌": "秋",
              "坎": "冬", "艮": "四季", "坤": "四季"}
SHUAI_MONTH = {"坤": "春", "艮": "春", "乾": "夏", "兌": "夏",
               "震": "秋", "巽": "秋", "離": "冬", "坎": "四季"}

# 地支五行
ZHI_WUXING = {"子": "水", "丑": "土", "寅": "木", "卯": "木", "辰": "土", "巳": "火",
              "午": "火", "未": "土", "申": "金", "酉": "金", "戌": "土", "亥": "水"}
ZHI_ORDER = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
# 辰戌丑未为四季月（土旺），不归春夏秋冬，否则旺衰表永不命中
SEASON_OF_ZHI = {"寅": "春", "卯": "春", "辰": "四季",
                 "巳": "夏", "午": "夏", "未": "四季",
                 "申": "秋", "酉": "秋", "戌": "四季",
                 "亥": "冬", "子": "冬", "丑": "四季"}

# 六冲 / 六合（用于六爻，亦可用于梅花外应）
LIU_CHONG = [("子", "午"), ("丑", "未"), ("寅", "申"), ("卯", "酉"), ("辰", "戌"), ("巳", "亥")]
LIU_HE = [("子", "丑"), ("寅", "亥"), ("卯", "戌"), ("辰", "酉"), ("巳", "申"), ("午", "未")]


def load_gua64():
    with ASSET.open(encoding="utf-8") as fh:
        return json.load(fh)


def hexagram_from_binary(binary, gua64=None):
    """6 位二进制（初爻在前）-> 64 卦条目。"""
    if len(binary) != 6 or set(binary) - {"0", "1"}:
        raise ValueError("binary 必须是 6 位 0/1 字符串，收到: %r" % (binary,))
    gua64 = gua64 or load_gua64()
    for item in gua64:
        if item["binary"] == binary:
            return item
    raise LookupError("未找到卦象 " + binary)


def binary_of(upper, lower):
    return GUA_BIN[lower] + GUA_BIN[upper]


def split_binary(binary):
    return BIN_GUA[binary[:3]], BIN_GUA[binary[3:]]


def hu_gua(binary):
    """互卦起例（卷一 L50）：去初爻与第六爻，中间四爻分作两卦。

    下互取二三四爻，上互取三四五爻。乾坤两纯卦的互卦仍是自身，故原文
    另戒「乾坤無互，互其變卦」（卷一 L52）；此特例在 paipan() 内处理。
    其余六纯卦（坎、离、震、巽、艮、兑）照常取互，不得一概套用。
    """
    lower_hu = binary[1:4]
    upper_hu = binary[2:5]
    return BIN_GUA[upper_hu], BIN_GUA[lower_hu]


def bian_gua(binary, dong):
    """变卦：动爻阴阳互变（卷一 L47「陽爻變陰，陰爻變陽」）。dong 为 1..6。"""
    idx = dong - 1
    flipped = list(binary)
    flipped[idx] = "1" if flipped[idx] == "0" else "0"
    return "".join(flipped), BIN_GUA["".join(flipped[3:])], BIN_GUA["".join(flipped[:3])]


def wuxing_relation(a, b):
    """a 对 b 的关系，a、b 为五行。返回 生/克/比和 及方向描述。"""
    if a == b:
        return "比和"
    if SHENG[a] == b:
        return "a生b"
    if SHENG[b] == a:
        return "b生a"
    if KE[a] == b:
        return "a克b"
    if KE[b] == a:
        return "b克a"
    return "无关"


def ti_yong(upper, lower, dong):
    """体用：动爻所在之卦为用，另一卦为体（卷二 L28 體用總訣）。"""
    dong_gua = lower if dong <= 3 else upper
    body = upper if dong <= 3 else lower
    return body, dong_gua


def paipan(upper, lower, dong, month_zhi=None, day_zhi=None):
    gua64 = load_gua64()
    if upper not in GUA_BIN or lower not in GUA_BIN:
        raise ValueError("卦名必须是八卦之一：" + "/".join(GUA_BIN))
    if not 1 <= dong <= 6:
        raise ValueError("动爻必须在 1..6")

    binary = binary_of(upper, lower)
    ben = hexagram_from_binary(binary, gua64)
    body, use = ti_yong(upper, lower, dong)
    hu_up, hu_low = hu_gua(binary)
    bian_bin, bian_up, bian_low = bian_gua(binary, dong)
    # 乾乾／坤坤无互（互仍自身），按卷一 L52 改取变卦之互。
    hu_note = None
    if binary in ("111111", "000000"):
        hu_up, hu_low = hu_gua(bian_bin)
        hu_note = "乾坤無互，互其變卦；卷一 L52"
    bian = hexagram_from_binary(bian_bin, gua64)

    body_wx = GUA_WUXING[body]
    use_wx = GUA_WUXING[use]
    # 互卦的体用按「體在上則上互為體之互」判（卷三 L53）：体卦所在位置决定哪个互卦属体。
    # 必须按爻位判（动爻 1–3 则体在下卦），不能按卦名相等——八纯卦上下同名会误判。
    if dong <= 3:
        hu_of_body, hu_of_use = hu_up, hu_low      # 体在上卦（上互＝体之互）
    else:
        hu_of_body, hu_of_use = hu_low, hu_up      # 体在下卦（下互＝体之互）

    yao_pos = yao_name(dong, binary[dong - 1] == "1")
    result = {
        "本卦": {"name": ben["name"], "seq": ben["seq"],
                 "upper": upper, "lower": lower, "binary": binary,
                 "guaci": ben["guaci"]},
        "動爻": dong,
        "動爻題": yao_pos,
        "動爻辭": next((y["text"] for y in ben["yaos"] if y["pos"] == yao_pos), None),
        "體卦": body, "用卦": use,
        "體五行": body_wx, "用五行": use_wx,
        "體用關係": _describe(use_wx, body_wx),
        "互卦": {"name": _name_of(hu_up, hu_low, gua64), "upper": hu_up, "lower": hu_low,
                 "體之互": hu_of_body, "用之互": hu_of_use, "說明": hu_note},
        "變卦": {"name": bian["name"], "upper": bian_up, "lower": bian_low,
                 "binary": bian_bin},
        # 用卦位置：动爻 1–3 时用卦在下，4–6 时在上；取变卦同位置之卦与体论生克。
        "變卦與體": _describe(GUA_WUXING[bian_low if dong <= 3 else bian_up], body_wx),
        "卦氣": [{"卦": g, "位": _gua_wei(g, body, use),
                  "旺": WANG_MONTH[g], "衰": SHUAI_MONTH[g]}
                 for g in dict.fromkeys([body, use])],
    }
    if month_zhi:
        if month_zhi not in SEASON_OF_ZHI:
            raise ValueError("月建须为十二支之一（子丑寅卯辰巳午未申酉戌亥），收到 %r"
                             % (month_zhi,))
        season = SEASON_OF_ZHI[month_zhi]
        result["月建"] = {"支": month_zhi, "季节": season,
                          "體旺衰": "旺" if WANG_MONTH[body] == season else
                                    ("衰" if SHUAI_MONTH[body] == season else "平"),
                          "用旺衰": "旺" if WANG_MONTH[use] == season else
                                    ("衰" if SHUAI_MONTH[use] == season else "平")}
    if day_zhi:
        if day_zhi not in ZHI_WUXING:
            raise ValueError("日辰须为十二支之一（子丑寅卯辰巳午未申酉戌亥），收到 %r"
                             % (day_zhi,))
        result["日辰"] = {"支": day_zhi, "五行": ZHI_WUXING[day_zhi]}
    return result


def basic_info(upper, lower):
    """只查「上卦+下卦」对应何卦、卦辞为何，不排动爻（用户只问卦名的场景）。"""
    if upper not in GUA_BIN or lower not in GUA_BIN:
        raise ValueError("卦名必须是八卦之一：" + "/".join(GUA_BIN))
    gua64 = load_gua64()
    binary = binary_of(upper, lower)
    ben = hexagram_from_binary(binary, gua64)
    return {"模式": "basic",
            "本卦": {"name": ben["name"], "seq": ben["seq"], "upper": upper, "lower": lower,
                     "binary": binary, "guaci": ben["guaci"]}}


def yao_name(dong, yang):
    """爻题：初九/初六、九二…、上九/上六。yang 为 True 表示阳爻。"""
    num = "九" if yang else "六"
    if dong == 1:
        return "初" + num
    if dong == 6:
        return "上" + num
    return num + "二三四五"[dong - 2]


def _gua_wei(g, body, use):
    if g == body == use:
        return "體用同卦"
    return "體" if g == body else "用"


def _name_of(up, low, gua64):
    return hexagram_from_binary(binary_of(up, low), gua64)["name"]


def _describe(target_wx, body_wx):
    """target 卦 对 体卦 的生克，措辞照卷二 L28 體用總訣原文。

    target_wx 是「他卦」五行，body_wx 是体卦五行：
      他生体 → 用生體（有進益之喜）
      体生他 → 體生用（有耗失之患，洩氣）
      他克体 → 用克體（諸事凶）
      体克他 → 體克用（諸事吉）
      相同   → 體用比和（百事順遂）
    """
    if target_wx == body_wx:
        return "體用比和（百事順遂）"
    if SHENG[target_wx] == body_wx:
        return "用生體（有進益之喜）"
    if SHENG[body_wx] == target_wx:
        return "體生用（有耗失之患，洩氣）"
    if KE[target_wx] == body_wx:
        return "用克體（諸事凶）"
    if KE[body_wx] == target_wx:
        return "體克用（諸事吉）"
    return "無生克"


def main(argv=None):
    ap = argparse.ArgumentParser(description="梅花易数/六爻 排盘核心")
    ap.add_argument("--upper", required=True, help="上卦，八卦名之一")
    ap.add_argument("--lower", required=True, help="下卦，八卦名之一")
    ap.add_argument("--dong", type=int, default=None,
                    help="动爻 1..6；不给则须加 --basic（只查卦名与卦辞）")
    ap.add_argument("--basic", action="store_true",
                    help="只查上下卦对应的卦名与卦辞，不排动爻")
    ap.add_argument("--month-zhi", help="月建地支，如 卯")
    ap.add_argument("--day-zhi", help="日辰地支，如 子")
    ap.add_argument("--json", action="store_true", help="输出 JSON（默认中文对齐文本）")
    args = ap.parse_args(argv)

    if args.dong is None and not args.basic:
        print("错误: 需要 --dong 1..6；若只想查卦名与卦辞，加 --basic", file=sys.stderr)
        return 2
    if args.basic and args.dong is not None:
        print("错误: --basic 与 --dong 不能同时给（--basic 不排动爻）", file=sys.stderr)
        return 2

    try:
        if args.basic:
            res = basic_info(args.upper, args.lower)
        else:
            res = paipan(args.upper, args.lower, args.dong, args.month_zhi, args.day_zhi)
    except (ValueError, LookupError) as exc:
        print("错误: " + str(exc), file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    b = res["本卦"]
    print("本卦 %s（%s上%s下，第%d卦） %s" % (b["name"], b["upper"], b["lower"], b["seq"], b["binary"]))
    print("卦辭 " + (b["guaci"] or ""))
    if res.get("模式") == "basic":
        return 0
    print("動爻 第%d爻 %s %s" % (res["動爻"], res["動爻題"], res["動爻辭"] or ""))
    print("體卦 %s(%s)  用卦 %s(%s)  -> %s" % (res["體卦"], res["體五行"],
                                               res["用卦"], res["用五行"], res["體用關係"]))
    h = res["互卦"]
    print("互卦 %s（%s上%s下） 體之互 %s  用之互 %s%s" % (
        h["name"], h["upper"], h["lower"], h["體之互"], h["用之互"],
        ("  （%s）" % h["說明"]) if h.get("說明") else ""))
    v = res["變卦"]
    print("變卦 %s（%s上%s下） 對體: %s" % (v["name"], v["upper"], v["lower"], res["變卦與體"]))
    if "月建" in res:
        m = res["月建"]
        print("月建 %s（%s） 體%s 用%s" % (m["支"], m["季节"], m["體旺衰"], m["用旺衰"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
