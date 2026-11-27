#!/usr/bin/env python3
"""起卦闸门与己身动静校正：占问够不够具体、状态问过没有、应期怎么加减。

为什么要有这个脚本
    原文把两件事定成起卦的前提，但两者都最容易被跳过：
      1. 「不動不占，不因事不占」（卷二 L300；卷一 L148 同）——心里没有具体的事，
         起出来的卦无处落点，断出来只能是一堆放之四海皆准的话。
      2. 己身動靜（行／走／坐／立／臥）是應期第二套算法的唯一参数（卷一 L179、
         卷二 L13）。没问就默认「坐」，整条应期会系统性偏慢一倍。
    本脚本不替模型去问用户，只做两件事：判定「现在能不能起卦」，以及在缺项时
    打印该问的原话；另附己身动静的应期校正算式，免得心算错。

用法
    python scripts/zhanwen.py gate --ask "这笔欠款年内能否收回" --state 坐
    python scripts/zhanwen.py gate --ask "帮我算算"          # 退出码 2，须先问
    python scripts/zhanwen.py yingqi --base 29 --state 行
    python scripts/zhanwen.py --cats
"""

import argparse
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 己身动静（卷一 L179、卷二 L13）。乘数是原文口径，无算式者标「推定」。
STATES = {
    "行": (0.5, "行則應速，以逐成卦之數，中分而取其半（卷一 L179）"),
    "走": (0.5, "走則愈速（卷二 L13）——原文只說「愈速」不給算式，暫與「行」同取半，屬推定"),
    "坐": (2.0, "坐則事應遲，當倍其成卦之數（卷一 L179）"),
    "立": (1.0, "立則半遲半速，止以成卦之數定之（卷一 L179）"),
    "臥": (2.0, "臥則愈遲（卷二 L13）——原文只說「愈遲」不給算式，暫與「坐」同取倍，屬推定"),
}

# 空话：出现这些而占问仍短，说明还没落到具体事上
VAGUE = ["随便", "隨便", "算算", "测测", "測測", "看看", "试试", "試試",
         "玩玩", "起一卦", "起個卦", "起个卦", "泛占", "占一下", "没事", "沒事"]

# 一次问两件事的信号（不阻断，但要提示拆开）
TWO_THINGS = ["顺便", "順便", "另外", "还有", "還有", "以及", "同时", "同時", "和我的"]

# 卷二 L68—L161 十八章，用作追问时的选项
CATS = [
    ("天時", "天气阴晴雨雪"),
    ("人事", "眼前某事顺不顺"),
    ("家宅", "家中平安、防盗"),
    ("屋舍", "买房、装修、宅运"),
    ("婚姻", "婚恋成败"),
    ("生產", "怀孕、生产"),
    ("飲食", "宴请、有无酒食"),
    ("求謀", "计划能不能成"),
    ("求名", "考试、升迁、名声"),
    ("求財", "进账、回款、盈利"),
    ("交易", "买卖、签约"),
    ("出行", "出门顺不顺、可否远行"),
    ("行人", "在外的人何时回"),
    ("謁見", "求见、拜访能否见到"),
    ("失物", "丢的东西在哪、能否找回"),
    ("疾病", "病情轻重、药性"),
    ("官訟", "官司胜负"),
    ("墳墓", "葬事吉凶（不刻期）"),
]


def gate(ask, state=None):
    """判定现在能不能起卦。返回 dict，可起卦为 False 时必须先问用户。"""
    ask = (ask or "").strip()
    need = []          # 必须先问，问了才可起卦
    warn = []          # 不阻断，但要在回答里说明

    if not ask:
        need.append("这次想算的是什么事？（一句话，能判断成败的那种）")
    else:
        core = ask.replace(" ", "")
        if len(core) < 4:
            need.append("「%s」还看不出要问什么，能否具体到一件事？" % ask)
        hits = [w for w in VAGUE if w in core]
        if hits and len(core) < 10:
            need.append("「%s」是空话，不能据此起卦。要算的具体是哪件事？" % ask)
        if any(t in core for t in TWO_THINGS):
            warn.append("占问里出现「%s」——一次只占一件事，请拆开分占"
                        % "／".join(t for t in TWO_THINGS if t in core))

    st = (state or "").strip()
    if not st:
        need.append("起卦这一刻你是什么状态：走／行／坐／立／臥？"
                    "（应期按己身动静加减，卷二 L13、卷一 L179；"
                    "不方便说就答「不说」，应期只给基期、不校正）")
    elif st in ("不说", "不說", "未知", "未给", "未給"):
        warn.append("己身状态未提供：应期只给基期，不加不减，须在输出里注明「未校正」")
        st = ""
    elif st not in STATES:
        need.append("状态「%s」不在原文五类里，请答走／行／坐／立／臥之一" % st)
        st = ""

    return {
        "可起卦": not need,
        "占问": ask,
        "己身状态": st or None,
        "需先追问": need,
        "提醒": warn,
        "依据": "不動不占，不因事不占（卷二 L300；卷一 L148）；餘則無故不占（卷一 L121）",
    }


def yingqi(base, state):
    """按己身动静校正应期基数。state 为空表示未提供，原样返回。"""
    base = float(base)
    st = (state or "").strip()
    if st in ("不说", "不說", "未知", "未给", "未給"):
        st = ""
    if st and st not in STATES:
        raise ValueError("状态须为 走／行／坐／立／臥 之一，收到 %r" % (state,))
    if not st:
        return {"基数": base, "状态": None, "乘数": 1.0, "结果": base,
                "依据": "己身動靜未提供，不加不減",
                "备注": "应期只给基期；输出须注明「未按己身动静校正」"}
    k, why = STATES[st]
    return {"基数": base, "状态": st, "乘数": k, "结果": round(base * k, 1),
            "依据": why, "备注": "推定" if st in ("走", "臥") else ""}


def main(argv=None):
    ap = argparse.ArgumentParser(description="起卦闸门与己身动静应期校正")
    ap.add_argument("--cats", action="store_true", help="列出十八类占问，供追问时给选项")
    sub = ap.add_subparsers(dest="cmd")

    g = sub.add_parser("gate", help="判定能否起卦")
    g.add_argument("--ask", required=True, help="用户要算的那件事，原话即可")
    g.add_argument("--state", help="己身状态：走／行／坐／立／臥；不给表示还没问")
    g.add_argument("--json", action="store_true")

    y = sub.add_parser("yingqi", help="按己身动静校正应期")
    y.add_argument("--base", type=float, required=True, help="未校正的应期基数")
    y.add_argument("--state", help="走／行／坐／立／臥；不给表示未提供")
    y.add_argument("--json", action="store_true")

    args = ap.parse_args(argv)

    if args.cats:
        print("十八类（卷二 L68—L161），追问时可直接给用户挑：")
        for i, (name, what) in enumerate(CATS, 1):
            print("  %2d %-3s %s" % (i, name, what))
        return 0

    if args.cmd == "gate":
        r = gate(args.ask, args.state)
        if args.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        else:
            print("【占问】%s" % (r["占问"] or "（空）"))
            print("【己身状态】%s" % (r["己身状态"] or "未提供"))
            if r["可起卦"]:
                print("【判定】可起卦。")
            else:
                print("【判定】暫不可起卦，先把下面这些问清楚：")
                for q in r["需先追问"]:
                    print("  - " + q)
            for w in r["提醒"]:
                print("【提醒】" + w)
            print("【依据】" + r["依据"])
        return 0 if r["可起卦"] else 2

    if args.cmd == "yingqi":
        try:
            r = yingqi(args.base, args.state)
        except ValueError as exc:
            print("错误: " + str(exc), file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        else:
            print("【基数】%s" % r["基数"])
            print("【己身状态】%s" % (r["状态"] or "未提供"))
            print("【乘数】×%s" % r["乘数"])
            print("【结果】%s" % r["结果"])
            print("【依据】%s" % r["依据"])
            if r["备注"]:
                print("【备注】" + r["备注"])
        return 0

    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
