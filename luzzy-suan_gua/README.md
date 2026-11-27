# 梅花易数 · 大衍筮法 · 六爻纳甲 占筮技能

一套可复算、可回溯的占筮技能：从选法起卦到定应期，每一步都有原文依据与脚本实现。
三套体系（梅花易数、大衍筮法、六爻纳甲）分立，共用六十四卦数据，**断法不混用**。

## 安装

把整个目录放进你的技能库目录（与本技能同级的 skills 路径下），无需编译、无需第三方包。
Python 3.8 及以上即可，全部脚本只用标准库。

## 前置条件

| 依赖 | 必需 | 缺失后果 | 安装 |
|---|---|---|---|
| python 3.8 及以上 | 必需 | 起卦、排盘、十三个占例自测全部无法运行，只能手工推算 | 系统多半自带；无则从 python.org 安装，安装时勾选 Add to PATH |
| python 标准库 json、argparse | 必需 | 脚本无法解析 `assets/gua64.json` 或命令行参数 | 随 Python 自带，无需单独安装 |
| 网络 | 可选 | 只影响重新抓取原文；离线时用 `references/corpus/` 已存文本，功能不缺 | 无 |
| 中文字体与 UTF-8 终端 | 可选 | 卦名、卦辞在终端显示为乱码，不影响计算 | Windows 下先执行 chcp 65001 或设 PYTHONUTF8=1 |

## 快速开始

跑一遍自测，确认脚本与卦例数据都正常：

```
python scripts/selftest.py
```

预期输出最后一行是 `13/13 通过`，十三例为观梅、牡丹、邻夜扣门、今日动静、西林寺额、老人有忧色、少年有喜色、牛哀鸣、鸡悲鸣、枯枝坠地、田姓屋宅、王姓屋宅、韩姓屋宅。

起卦前先过占问闸门，确认要算的是一件具体的事、并问明己身状态：

```
python scripts/zhanwen.py --cats
python scripts/zhanwen.py gate --ask "这笔欠款年内能否收回" --state 立
python scripts/zhanwen.py gate --ask "帮我算算"     # 退出码 2：先问清要算什么事
```

用户只说「帮我算算」「起一卦吧」时，退出码 2，必须先问清具体占问；己身状态（走／行／坐／立／卧）也必须问，答「不说」则应期不校正。

按时间起一卦，并做三方对账（手算结果作为参数传入）：

```
python scripts/qigua.py time --year-zhi 辰 --month 12 --day 17 --hour-zhi 申
python scripts/verify.py time --year-zhi 辰 --month 12 --day 17 --hour-zhi 申 --upper 兌 --lower 離 --dong 1
```

断卦前取卦象原页（`--fetch` 联网核对）：

```
python scripts/guawiki.py 革
python scripts/guawiki.py 革 --fetch
```

已有卦象时直接排盘：

```
python scripts/paipan.py --upper 乾 --lower 震 --dong 3 --month-zhi 卯
```

加 `--json` 输出机器可读结构，便于二次处理。

## 目录

| 路径 | 内容 |
|---|---|
| SKILL.md | 入口：路由、工作流、输出契约、自检 |
| INDEX.md | 全库地图 |
| references/01-knowledge-overview.md | 十章一览与三套体系对照 |
| references/knowledge/ | 十章知识库，ch01 至 ch10 |
| references/capabilities/ | 三张能力卡：起卦、排盘复算、断卦 |
| references/shared/glossary.md | 术语表 |
| references/corpus/ | 一百七十份原文 ＋ 索引／合并档，按 zhouyi、meihua、xinyuan 三组 |
| scripts/ | 占问闸门、起卦器、排盘器、三方对账、卦象取页、回归自测 |
| assets/ | 六十四卦全量数据、十三个占例期望值 |
| templates/ | 占卜记录卡、排盘输出模板 |

## 六个脚本

| 脚本 | 作用 | 常用子命令 |
|---|---|---|
| scripts/zhanwen.py | 占问闸门、己身状态、应期动静校正 | gate、yingqi、--cats |
| scripts/qigua.py | 起卦 | time、count、chars、zihua、zhangchi、chuncun、duanfa、sound、numbers |
| scripts/paipan.py | 排盘 | 本卦、互卦、变卦、体用、生克、卦气 |
| scripts/verify.py | 年月日起卦三方对账 | time（手算／独立复算／主脚本） |
| scripts/guawiki.py | 取卦象原页 | 卦名、--seq、--fetch、--list、--json |
| scripts/selftest.py | 回归 | 十三例逐项断言 ＋ 22 条结构不变式 |

从开口到断语有三道闸，顺序不可倒：

1. **占问闸门**：`zhanwen.py gate` 退出码 0 才起卦。原文「不動不占，不因事不占」（卷二 L300），没有具体的事就不占，先问用户要算什么；己身状态也要问，不得默认「坐在电脑前」。
2. **起卦三方对账**：模型手算、`verify.py` 独立复算、`qigua.py` 主脚本三方一致，才准许断卦；不一致时脚本以退出码 2 结束，必须重算。
3. **断卦先读原页**：先 `python scripts/guawiki.py <卦名>` 读出卦辞、六爻、彖、象的原页行号，结论逐条引用；`--fetch` 可联网与维基文库逐字比对。

断卦的输出顺序固定：**先逐字抄原文（卦辞、动爻爻辞、大象，带行号）→ 逐句释文 → 落到占问上逐层详解（卦象取义、体用主客、互卦过程、变卦结局、动爻转折、旺衰外应）→ 一句结论 → 应期**。详解不得短于原文部分，也不得写成与所问之事无关的泛论。

起卦器的余数规则：除八余 0 作坤（八），除六余 0 作上爻（六）。
**原文只写了「不满六」与「过六数」两种情形，余 0 作六是通行推定**，脚本照此实现并在输出中标明，引用时不要当成原文明文。

## 语料与可信度

- 周易白文：维基文库 73 页（64 卦 + 9 篇十翼）逐页抓取清洗，45467 字符（码点口径）／汉字 31791／3012 行；按 UTF-16 码元计为 45468（「睽」页含非 BMP 字「𧤊」）。爻位去重 386。
- 梅花易数：维基文库三卷本 + 序 + 附录，42682 字符，12 篇 112 节。
- 历代底本十二种：朱熹筮仪、性理大全考变占、程迥古占法、黄宗羲占法、左传筮例、王弼略例、京氏易传、火珠林、卜筮正宗、增删卜易、皇极经世选卷、四库总目节录。
- 每份文本开头有元数据头，标明书名、可信度等级、来源 URL、抓取时间、汉字数。
- 卦页在线核对：`python scripts/guawiki.py --fetch-all` 对六十四卦逐页抓维基文库 `action=raw` 比对（串行、每页间隔 0.2 s），64/64 逐字一致（2026-11-20 实测）；单卦用 `guawiki.py <卦名> --fetch`。
- 分级判据与异文清单见 `references/knowledge/ch10-xinyuan-banben.md`。

## 许可

- 代码与知识库文本：CC BY-SA 4.0。
- 原文语料：维基文库来源部分为 CC BY-SA 4.0 且原文页挂 PD-old；四库本转录属公有领域。
- 未收录殆知阁、Kanripo 的任何文本（两者仓库均无 LICENSE），仅用于校勘比对。
- 对再分发的要求：署名 + 相同方式共享 + 保留来源 URL。详见 `notice-source.md`。

## 边界

- 不含八字、紫微、奇门、六壬、风水罗盘。
- 不做医疗、法律、投资建议；卦象解读属传统文化实践，不构成专业意见。
- 未与扫描本逐字校勘，底本为电子转录本；关键引文请按 ch10 的异文清单核对。
- 六爻纳甲脚本未实现装卦自动化，需按 ch08 的表手工装配或自行扩展。
