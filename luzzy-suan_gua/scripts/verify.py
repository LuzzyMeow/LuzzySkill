#!/usr/bin/env python3
"""起卦三方对账：手算结果 / 独立复算 / 主脚本复算，三方必须一致。

为什么要有这个脚本
    梅花起卦只有四则运算，错一位就换一卦。模型手算与 qigua.py 用的是同一套
    规则说明，若两者都记错了规则，互相印证也发现不了。故本脚本另写一份
    独立的算式实现（不 import qigua 的取卦函数），形成三方对账：

        甲方：调用者手算并传入的 --upper / --lower / --dong
        乙方：本脚本内置的独立实现（只依赖卦名表）
        丙方：qigua.py 的 qigua_time()

    三方一致才算起卦成立；任何一方不同，脚本以退出码 2 结束，调用方必须停下
    来查错，不得择一采信。

用法
    python scripts/verify.py time --year-zhi 辰 --month 12 --day 17 --hour-zhi 申 \
        --upper 兌 --lower 離 --dong 1
    python scripts/verify.py time ... --json

口径（与原文一致，见 references/corpus/meihua/raw/卷一.txt L43—L55）
    上卦 =（年支数 + 月 + 日 + 附加数）÷ 8 的余数，余 0 作 8（坤）
    下卦 =（上卦总数 + 时支数）÷ 8 的余数，余 0 作 8（坤）
    動爻 =（上卦总数 + 时支数）÷ 6 的余数，余 0 作 6（上爻，属通行推定）
"""

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent

# 独立实现：不引用 qigua / paipan 的任何取卦函数
ZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
NUM2GUA = {1: "乾", 2: "兌", 3: "離", 4: "震", 5: "巽", 6: "坎", 7: "艮", 8: "坤"}
GUA_SET = set(NUM2GUA.values())


def mod8(n):
    """卦以八除：余 0 作坤（八）。"""
    r = n % 8
    return 8 if r == 0 else r


def mod6(n):
    """爻以六除：余 0 作上爻（六）。"""
    r = n % 6
    return 6 if r == 0 else r


def trace_time(year_zhi, month, day, hour_zhi, extra=0):
    """独立复算，返回 (上卦, 下卦, 動爻, 逐步算式行)。"""
    if year_zhi not in ZHI:
        raise ValueError("年支须为十二支之一：%s" % "、".join(ZHI))
    if hour_zhi not in ZHI:
        raise ValueError("時支须为十二支之一：%s" % "、".join(ZHI))
    if not 1 <= month <= 12:
        raise ValueError("月须在 1—12 之间")
    if not 1 <= day <= 30:
        raise ValueError("日须在 1—30 之间")

    y = ZHI.index(year_zhi) + 1
    h = ZHI.index(hour_zhi) + 1
    base = y + month + day + extra
    total = base + h

    up_q, up_r = divmod(base, 8)
    low_q, low_r = divmod(total, 8)
    dong_q, dong_r = divmod(total, 6)

    up_i = mod8(base)
    low_i = mod8(total)
    dong = mod6(total)

    note = "（余 0，按通行推定作上爻）" if dong_r == 0 else ""
    extra_txt = " + 附加數%d" % extra if extra else ""
    rows = [
        "年支 %s = %d" % (year_zhi, y),
        "年月日合 = %d + %d + %d%s = %d" % (y, month, day, extra_txt, base),
        "上卦 = %d ÷ 8 = %d 余 %d → %s" % (base, up_q, up_r, NUM2GUA[up_i]),
        "加時 %s = %d → %d" % (hour_zhi, h, total),
        "下卦 = %d ÷ 8 = %d 余 %d → %s" % (total, low_q, low_r, NUM2GUA[low_i]),
        "動爻 = %d ÷ 6 = %d 余 %d → 第 %d 爻%s" % (total, dong_q, dong_r, dong, note),
    ]
    return NUM2GUA[up_i], NUM2GUA[low_i], dong, rows


def gua_name(upper, lower):
    """从 assets/gua64.json 按上下卦取卦名，不经过二进制换算。"""
    data = json.loads((ROOT / "assets" / "gua64.json").read_text(encoding="utf-8"))
    for g in data:
        if g["upper"] == upper and g["lower"] == lower:
            return g["seq"], g["name"]
    return None, None


def main(argv=None):
    ap = argparse.ArgumentParser(description="起卦三方对账（手算 / 独立复算 / 主脚本）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("time", help="年月日時起例的三方对账")
    s.add_argument("--year-zhi", required=True)
    s.add_argument("--month", type=int, required=True)
    s.add_argument("--day", type=int, required=True)
    s.add_argument("--hour-zhi", required=True)
    s.add_argument("--extra", type=int, default=0, help="起卦加數例的附加數")
    s.add_argument("--upper", required=True, help="手算所得上卦")
    s.add_argument("--lower", required=True, help="手算所得下卦")
    s.add_argument("--dong", type=int, required=True, help="手算所得動爻 1—6")
    s.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    try:
        up, low, dong, rows = trace_time(args.year_zhi, args.month, args.day,
                                         args.hour_zhi, args.extra)
    except ValueError as e:
        print("输入有误：%s" % e)
        return 2

    if args.upper not in GUA_SET or args.lower not in GUA_SET:
        print("输入有误：上下卦须为乾兌離震巽坎艮坤之一")
        return 2
    if not 1 <= args.dong <= 6:
        print("输入有误：動爻须在 1—6 之间")
        return 2

    # 丙方：主脚本
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from qigua import qigua_time  # noqa: E402
        main_res = qigua_time(args.year_zhi, args.month, args.day,
                              args.hour_zhi, extra=args.extra)
        main_up = main_res["上卦"]
        main_low = main_res["下卦"]
        main_dong = main_res["動爻"]
        main_err = None
    except Exception as e:  # 主脚本不可用时如实降级，不假装通过
        main_up = main_low = main_dong = None
        main_err = "%s: %s" % (type(e).__name__, e)

    hand_ok = (args.upper == up and args.lower == low and args.dong == dong)
    main_ok = (main_up == up and main_low == low and main_dong == dong)
    seq, name = gua_name(up, low)

    result = {
        "input": {"year_zhi": args.year_zhi, "month": args.month, "day": args.day,
                  "hour_zhi": args.hour_zhi, "extra": args.extra},
        "hand": {"upper": args.upper, "lower": args.lower, "dong": args.dong},
        "independent": {"upper": up, "lower": low, "dong": dong, "trace": rows},
        "main_script": {"upper": main_up, "lower": main_low, "dong": main_dong,
                        "error": main_err},
        "hexagram": {"seq": seq, "name": name},
        "pass": bool(hand_ok and main_ok),
    }
    if hand_ok and main_ok:
        result["判定"] = "三方一致"
    elif not hand_ok:
        result["判定"] = "手算與獨立復算不一致：應為 %s／%s／%d" % (up, low, dong)
    else:
        result["判定"] = "主腳本與獨立復算不一致：應為 %s／%s／%d" % (up, low, dong)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["pass"] else 2

    print("【輸入】%s年 %d月 %d日 %s時%s" % (
        args.year_zhi, args.month, args.day, args.hour_zhi,
        "，附加數 %d" % args.extra if args.extra else ""))
    print("【甲方·手算】上卦 %s ／ 下卦 %s ／ 動爻 %d" % (args.upper, args.lower, args.dong))
    print("【乙方·獨立復算】")
    for r in rows:
        print("  " + r)
    if main_err:
        print("【丙方·主腳本】不可用：%s" % main_err)
    else:
        print("【丙方·主腳本】上卦 %s ／ 下卦 %s ／ 動爻 %d" % (main_up, main_low, main_dong))
    if name:
        print("【本卦】第 %d 卦 %s（%s上%s下）" % (seq, name, up, low))

    if hand_ok and main_ok:
        print("【判定】三方一致，起卦成立。")
        return 0
    if not hand_ok:
        print("【判定】手算與獨立復算不一致：應為 %s／%s／%d。請逐步重算後再起卦。" % (up, low, dong))
    if not main_ok:
        print("【判定】主腳本與獨立復算不一致：腳本 %s／%s／%s，復算 %s／%s／%d。先查腳本。" % (
            main_up, main_low, main_dong, up, low, dong))
    return 2


if __name__ == "__main__":
    sys.exit(main())
