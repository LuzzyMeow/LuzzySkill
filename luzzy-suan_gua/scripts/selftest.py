#!/usr/bin/env python3
"""自检：用 assets/cases.json 的 13 个原文占例回归起卦与排盘。

这些占例出自 references/corpus/meihua/raw/卷一.txt（觀梅占至驗色占）与
卷二.txt（田姓 L357、王姓 L359、韓姓 L361 屋宅占，場景見 L354），原文给出
了推演过程与所得卦，因此可以当回归基准。

用法：
    python scripts/selftest.py          # 跑全部
    python scripts/selftest.py -v       # 打印每一例的推演

退出码 0 表示 13 例全过；非 0 表示有断言失败。
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import qigua  # noqa: E402
import zhanwen  # noqa: E402
from paipan import binary_of, hu_gua  # noqa: E402

CASES = HERE.parent / "assets" / "cases.json"


def run_case(c):
    e = c["expect"]
    m = c["method"]
    p = c.get("params", {})
    if m == "time":
        r = qigua.qigua_time(p["year_zhi"], p["month"], p["day"], p["hour_zhi"],
                             extra=p.get("extra", 0))
    elif m == "count":
        r = qigua.qigua_count(p["count"], p["hour_zhi"])
    elif m == "sound":
        r = qigua.qigua_count2(p["shang"], p["xia"], p["hour_zhi"])
    elif m == "chars":
        if "shang_zihua" in p:
            r = qigua.qigua_zihua(p["shang_zihua"], p["xia_zihua"])
        else:
            r = qigua.qigua_chars(p["text"], split=p.get("split"),
                                  tones=p.get("tones"))
    elif m == "duanfa":
        r = qigua.qigua_duanfa(p["wu"], p["fang"], p["hour_zhi"])
    elif m == "zhangchi":
        r = qigua.qigua_zhangchi(p["zhang"], p["chi"])
    elif m == "chuncun":
        r = qigua.qigua_chuncun(p["chi"], p["cun"], p["hour_zhi"])
    elif m == "numbers":
        r = qigua.qigua_numbers(p["up"], p["low"], p["dong"])
    else:
        raise SystemExit("未知起卦法：" + m)

    pp = r["排盤"]
    up, lo = hu_gua(binary_of(r["上卦"], r["下卦"]))
    got = (r["上卦"], r["下卦"], r["動爻"], pp["本卦"]["name"], up, lo,
           pp["變卦"]["name"])
    exp = (e["upper"], e["lower"], e["dong"], e["ben"], e["hu_up"], e["hu_low"],
           e["bian"])
    return r, got, exp


def invariants():
    """结构不变式：补 13 占例覆盖不到的分支（八纯卦、乾坤無互、四季月、余 0、字占分卦、占问闸门、己身动静）。"""
    from paipan import paipan
    checks = []

    def add(name, actual, expected):
        checks.append((name, actual, expected))

    add("chars_split(3)", qigua.chars_split(3), (1, 2))
    add("chars_split(4)", qigua.chars_split(4), (2, 2))
    add("chars_split(5)", qigua.chars_split(5), (2, 3))
    add("chars_split(9)", qigua.chars_split(9), (4, 5))
    add("num_to_gua(8)", qigua.num_to_gua(8), "坤")
    add("num_to_gua(0)", qigua.num_to_gua(0), "坤")

    # 余 0 作上爻（通行推定，输出须有「註」）
    r = qigua.qigua_time("辰", 12, 16, "申")
    add("餘0→上爻", (r["動爻"], r["餘數"]["動爻"]), (6, 6))

    # 八纯卦：体之互随爻位变化（不能按卦名相等判）
    for d in range(1, 7):
        h = paipan("坎", "坎", d)["互卦"]
        add("坎坎d%d體之互" % d, h["體之互"], h["upper"] if d <= 3 else h["lower"])

    # 乾坤無互，互其變卦
    h = paipan("乾", "乾", 4)["互卦"]
    add("乾乾無互", (h["name"] != "乾", bool(h["說明"])), (True, True))
    # 坤坤初爻變為復，復之互本即坤坤 —— 故只验「取变卦之互」与说明，不验名字变化
    h = paipan("坤", "坤", 1)["互卦"]
    bian = binary_of("坤", "坤")
    bits = [int(c) for c in bian]
    bits[0] ^= 1
    hu = hu_gua("".join(str(b) for b in bits))
    add("坤坤無互", ((h["upper"], h["lower"]) == hu, bool(h["說明"])), (True, True))

    # 變卦與體：取用卦所在位置的变卦论生克
    add("乾乾d4變卦與體", "體克用" in paipan("乾", "乾", 4)["變卦與體"], True)
    add("兌兌d4變卦與體", "體生用" in paipan("兌", "兌", 4)["變卦與體"], True)

    # 四季月：辰戌丑未 → 坤艮旺、坎衰
    add("坤辰月", paipan("乾", "坤", 4, month_zhi="辰")["月建"]["體旺衰"], "旺")
    add("坎丑月", paipan("乾", "坎", 4, month_zhi="丑")["月建"]["體旺衰"], "衰")
    add("乾寅月", paipan("震", "乾", 4, month_zhi="寅")["月建"]["體旺衰"], "平")

    # 五行生克方向
    add("乾金遇離火", "用克體" in paipan("乾", "離", 1)["體用關係"], True)
    # 爻题：初/上 与阴阳
    add("爻題", (paipan("乾", "乾", 1)["動爻題"], paipan("坤", "乾", 6)["動爻題"]),
        ("初九", "上六"))

    # 占问闸门与己身状态（zhanwen.py）：空话不起卦、状态必问、答「不说」放行但不校正
    g = zhanwen.gate("帮我算算", None)
    add("闸门空话不可起卦", (g["可起卦"], len(g["需先追问"])), (False, 2))
    g = zhanwen.gate("这笔欠款年内能否收回", "坐")
    add("闸门占问状态齐备", (g["可起卦"], g["己身状态"]), (True, "坐"))
    g = zhanwen.gate("这笔欠款年内能否收回", None)
    add("状态未给须追问", (g["可起卦"], any("状态" in q for q in g["需先追问"])),
        (False, True))
    g = zhanwen.gate("这笔欠款年内能否收回", "不说")
    add("状态答不说放行", (g["可起卦"], bool(g["提醒"])), (True, True))
    add("状态越界须追问", zhanwen.gate("这笔欠款年内能否收回", "躺")["可起卦"], False)
    add("两事须提醒", bool(zhanwen.gate("顺便帮我看看婚姻和求财", "立")["提醒"]), True)
    add("应期坐倍", zhanwen.yingqi(29, "坐")["结果"], 58.0)
    add("应期行半", zhanwen.yingqi(29, "行")["结果"], 14.5)
    add("应期立不变", zhanwen.yingqi(29, "立")["结果"], 29.0)
    add("应期未提供不校正",
        (zhanwen.yingqi(29, None)["结果"], zhanwen.yingqi(29, None)["乘数"]),
        (29.0, 1.0))
    return checks


def main(argv=None):
    ap = argparse.ArgumentParser(description="13 个原文占例回归自检")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args(argv)

    checks = invariants()
    bad_inv = []
    for name, actual, expected in checks:
        if actual != expected:
            print("FAIL[不变式] %s：得 %r，期 %r" % (name, actual, expected))
            bad_inv.append(name)
    print("不变式 %d/%d 通过" % (len(checks) - len(bad_inv), len(checks)))
    print()

    cases = json.loads(CASES.read_text(encoding="utf-8"))
    if isinstance(cases, dict):
        cases = cases.get("cases", [])
    bad = []
    for c in cases:
        try:
            r, got, exp = run_case(c)
        except Exception as exc:  # noqa: BLE001
            print("ERROR %s: %s" % (c["name"], exc))
            bad.append(c["name"])
            continue
        if got == exp:
            print("ok   %s" % c["name"])
            if args.verbose:
                print("     " + r["推演"])
        else:
            print("FAIL %s" % c["name"])
            print("     得 %s" % (got,))
            print("     期 %s" % (exp,))
            bad.append(c["name"])

    print()
    print("%d/%d 通过" % (len(cases) - len(bad), len(cases)))
    if bad or bad_inv:
        if bad:
            print("失败：" + "、".join(bad))
        if bad_inv:
            print("不变式失败：" + "、".join(bad_inv))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
