# 技能索引

本技能的全部可读内容按「先体系、再操作、后底本」三层组织。
每一行给出文件路径与一句话用途，便于直接定位而不必通读。

## 一、入口

| 文件 | 用途 |
|---|---|
| SKILL.md | 技能入口：前置条件、强制三验证（占问闸门／起卦对账／卦象原页）、路由、工作流、输出契约八项 |
| README.md | 面向使用者的说明与安装、许可 |
| INDEX.md | 本文件，全库地图 |
| notice-source.md | 来源与许可声明、底本清单 |
| test-prompts.json | 触发词与边界用例（正例 8 / 反例 6 / 边界 11） |

## 二、体系总览

| 文件 | 用途 |
|---|---|
| references/01-knowledge-overview.md | 十章一览、三套体系对照、章节依赖、四种读法 |
| references/02-capability-overview.md | 三张能力卡的分工与交接顺序、输出契约八项 |

## 三、知识库十章

| 章 | 文件 | 一句话 |
|---|---|---|
| 一 | references/knowledge/ch01-bagua-jichu.md | 先天卦数、八卦二进制口径、五行生克旺衰 |
| 二 | references/knowledge/ch02-qigua.md | 十二种起卦入口（脚本覆盖 9 个）、卦以八除、爻以六除 |
| 三 | references/knowledge/ch03-duangua.md | 体用互变四步总诀、不拘体用的四个反例 |
| 四 | references/knowledge/ch04-leixiang.md | 八卦万物类象 27 类目大表与取象速查 |
| 五 | references/knowledge/ch05-sanyao-shiying.md | 三要十应、外应取象、动静向背 |
| 六 | references/knowledge/ch06-yingqi.md | 应期四套算法、全卦成数、分事刻期 |
| 七 | references/knowledge/ch07-shijia-zhan.md | 十八类分占、失物方位、疾病药性与六爻逐爻断 |
| 八 | references/knowledge/ch08-liuyao-najia.md | 八宫世应、纳甲六亲六神、用神与断卦树 |
| 九 | references/knowledge/ch09-dayan-shifa.md | 大衍十八变、朱熹七条占法、左传十三例 |
| 十 | references/knowledge/ch10-xinyuan-banben.md | 信源分级、版本谱系、异文清单、许可 |

## 四、能力卡

| 文件 | 用途 |
|---|---|
| references/capabilities/qigua.md | 从问题到卦象：选法、算式、参数校验 |
| references/capabilities/paipan-fusuan.md | 排盘复算：互卦、变卦、体用归属的机械校验 |
| references/capabilities/duangua.md | 从卦象到断语：原文开篇、四层叠加、反例检查 |

## 五、共享与模板

| 文件 | 用途 |
|---|---|
| references/shared/glossary.md | 27 条术语，按主题相近排列 |
| templates/zhanbu-jilu.md | 占卜记录卡：一次占问的完整留痕格式 |
| templates/paipan-shuchu.md | 排盘输出的标准版式 |

## 六、脚本与数据

| 文件 | 用途 |
|---|---|
| scripts/qigua.py | 起卦器，九个子命令 |
| scripts/zhanwen.py | 占问闸门（问清要算什么）与己身状态追问、应期动静校正 |
| scripts/verify.py | 年月日起卦三方对账（手算／独立复算／主脚本） |
| scripts/guawiki.py | 卦象原页取页与在线核对（断卦前必读） |
| scripts/paipan.py | 排盘器，输出体用互变与卦气 |
| scripts/selftest.py | 十三个占例的回归自测 |
| assets/gua64.json | 六十四卦全量数据（卦辞、爻辞、彖、二进制） |
| assets/cases.json | 十三个占例的机器可读期望值 |

## 七、原文语料

| 路径 | 内容 |
|---|---|
| references/corpus/zhouyi/ | 周易 64 卦 + 十翼，148 文件 |
| references/corpus/meihua/ | 梅花易数三卷、序、附录，10 文件 |
| references/corpus/xinyuan/ | 十二种历代底本，含筮仪、考变占、京氏易传、火珠林、卜筮正宗、增删卜易 |
| references/corpus/corpus-index.json | 全部语料的字数与 SHA256 清单 |
| references/corpus/corpus-readme.md | 语料来源、清洗口径、校勘记录 |
