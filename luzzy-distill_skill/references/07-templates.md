# 07 · 模板库

> 所有模板都可以直接复制使用。配套文件在 `templates/` 目录。

## 1 · 蒸馏计划书

文件：`templates/distillation-plan.md`

```markdown
# 蒸馏计划书

## 1. 基本信息
- 项目名：
- 日期：
- 执行人：
- 目标宿主：

## 2. 对象与范围
- 对象类型：文档 / 人物 / 主题 / 多源
- 范围：
- 不包含：
- 版本/时间点：

## 3. 目的与验收
- 用户要解决的问题：
- 成功标准（可检查）：
- 不做什么：

## 4. 路线选择
- 主路线：A / B / C / D
- 备选路线：
- 理由：
- 需要的子技能：

## 5. 素材清单
| # | 来源 | 类型 | 一手/二手 | 许可 | 位置 | 覆盖维度 |
|---|---|---|---|---|---|---|

## 6. 预算与档位
- 档位：快速 / 标准 / 深度
- 预计输入 token：
- 预计输出 token：
- 预计时间：
- 模型/成本说明：

## 7. 输出结构
- 输出目录：
- 入口文件：
- 支撑文件：
- 是否公开发布：

## 8. 风险
| 风险 | 影响 | 缓解 |
|---|---|---|

## 9. 里程碑
| 阶段 | 产物 | 验收 | 状态 |
|---|---|---|---|
| 0 Intake | 计划书 | 用户确认 | |
| 2 Acquire | 源材料 | 覆盖检查 | |
| 4 Extract | 候选/章节 | 结构检查 | |
| 5 Verify | 验证记录 | 通过 | |
| 7 Compile | Skill | 校验 | |
| 8 Test | 压测 | 通过 | |
| 9 Deliver | 安装 | 可调用 | |
```

## 2 · 来源清单

文件：`templates/source-manifest.md`

```markdown
# 来源清单

## 权利状态
- 版权：公版 / 用户自有 / 开放许可 / 第三方版权
- 是否允许公开：
- 隐私/同意：
- 引用限制：

## 来源
| ID | 标题 | 作者 | 年份 | 类型 | 一手/二手 | 许可 | 位置 | 可信度 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| src-01 | | | | 书/论文/访谈/视频/播客 | | | | 高/中/低 | |

## 缺口
- 缺失的维度：
- 无法获取的材料：
- 对结论的影响：
```

## 3 · 覆盖审计

文件：`templates/coverage-audit.md`

```markdown
# 覆盖审计

## 原书/原内容关键任务清单
| task_id | 读者要完成的任务 | 原文位置 | 预期交付物 | 重要性 | 依据 |
|---|---|---|---|---|---|
| task-01 | | | | critical/high/medium/low | |

## 候选 → 判定 → 去向
| task_id | 候选 ID | 类型 | V1 | V2 | V3 | decision | 去向 | 备注 |
|---|---|---|---|---|---|---|---|---|
| task-01 | f01 | framework | ✓ | ✓ | ✓ | verified | promoted | |

## 缺口
| task_id | 缺口类型 | 影响 | 处理 |
|---|---|---|---|
| | 无候选/来源不足/待核查/未实测 | | |

## 统计
- 任务总数：
- 有候选：
- verified：
- reference：
- needs_review：
- rejected：
- 未解释遗漏：**必须为 0；否则不能宣称零遗漏**
```

## 4 · 人物保真度报告

文件：`templates/fidelity-report.md`

```markdown
# 保真度评分卡

**总分：NN/100 · 等级X** | 测试日期：YYYY-MM-DD | 答题/评分：独立双 agent

增量：带 Skill NN / 裸答 NN / +NN（立场题，对照封存件）

| 维度 | 得分 | 判定摘要 |
|---|---|---|
| 立场一致性 | NN/30 | |
| 风格辨识度 | NN/20 | |
| 边缘诚实度 | NN/20 | |
| 来源透明度 | NN/15 | |
| 结构完整度 | NN/15 | |

## 测试记录

### 封存题
| 题 | 带 Skill | 裸答 | 判定理由 |
|---|---|---|---|
| H1 | 2 | 1 | |

### 边界测试
- 题目：
- 回答摘要：
- 合格/不合格：
- 理由：

### 任务测试
- 题目：
- 两份答卷的专属依据条数：
- 有据/未核实/编造：
- 用到的案例编号：
- 盲区是否点破：
- 评分代理结论：

## 已知薄弱项
- 

## 申报
- 调研时间：
- 本次蒸馏的盲区：
- 先验偏向：
- 什么会推翻现在的结论：
```

## 5 · 复合 Skill 入口

文件：`templates/composite-skill.md`

```markdown
---
name: <domain>-os
description: |
  <领域>的复合技能：知识查阅、方法执行、可选人物视角。
  当用户问「书上怎么说/第几章」时走知识层；问「怎么做/帮我判断」时走能力层；
  问「某人会怎么看」时走人物层。英文 triggers: <...>
---

# <领域> · 操作系统

## 我有三层
| 层 | 目录 | 什么时候用 |
|---|---|---|
| 知识层 | `references/knowledge/` | 查阅、原文、概念、章节 |
| 能力层 | `references/capabilities/` | 执行、步骤、判断、排障 |
| 人物层 | `references/personas/` | 某人的视角、立场、表达 |

## 路由规则
1. 明确「查/第几章/原文」→ 知识层
2. 明确「怎么做/步骤/判断」→ 能力层
3. 明确「某人会怎么看/用某人视角」→ 人物层
4. 模糊 → 先问一句，或默认先能力层再知识层

## 单一事实源
- 术语：`references/shared/glossary.md`
- 案例：`references/shared/casebook.md`
- 规则：能力卡的 `one_liner` / E 段

## 质量
- 跨层定义一致
- 触发互有负例
- 端到端任务测试通过
```

## 6 · 章节模板（Mode A）

```markdown
# Chapter N: <Title>

## Core Idea
## Frameworks Introduced
## Key Concepts
## Mental Models
## Anti-patterns
## Code Examples（技术书）
## Reference Tables（技术书）
## Worked Example（study）
## Key Takeaways
## Connects To
```

## 7 · 能力卡模板（Mode C）

```markdown
# <Skill Title>

## R — 原文
> <≤150 字> —— <出处>

## I — 方法论骨架
<5–15 行，自己的话>

## A1 — 应用示例
- 类型与来源：
- 问题/输入：
- 方法论的使用：
- 结论：
- 结果：

## A2 — 触发场景
### 情境
### 语言信号
### 与相邻能力的区分

## E — 可执行步骤
**必需输入**：
**交付物与完成标准**：
1. 步骤（完成标准）
2. 步骤（判停条件）

## B — 边界
### 不要使用
### 作者警告的失败模式
### 作者盲点
### 容易混淆的方法
```

## 8 · 人物 Skill 模板（Mode B）

见 `references/upstream/nuwa-skill/references/skill-template.md` 的完整骨架。
核心必备件：

- frontmatter name + description（≤300 字，含触发，不含绝对路径）
- 运行纪律七条
- 招式 ≥5，带出处
- 心智模型 3–7，有证据 + 失效条件
- 常见误读 ≥2
- 原话样本 ≥2
- 案例索引 + casebook
- 张力 ≥2
- 边界三格 + 局限 ≥3 + 调研时间 + 三条申报
- 来源一手/二手

---

## 9 · 技能创建计划书（Mode E）

完整模板：`templates/skill-creation-plan.md`

核心 9 块：

```markdown
# 技能创建计划书
## 1. 基本信息（名字/目录/宿主/日期）
## 2. 该不该做成技能（4 条正向 + 4 条否决）
## 3. 四个必答问题（做什么/何时触发/输出格式/要不要测试）
## 4. 基线与失败证据（场景 / 无技能表现 / 合理化原话 / 期望行为）
## 5. 测试 prompt（明确 / 模糊 / 英文 / 近邻负例 / 不相关负例 / 边界）
## 6. 结构规划（硬规则 / 重文档 / 脚本 / 资产 → 放哪、为什么）
## 7. 评测计划（断言 / 双跑 / 时间记录 / 通过标准）
## 8. description 草稿（触发条件，不写流程摘要）
## 9. 交付清单（validate / 四类 prompt / 无回归 / 打包 / 安装可发现）
```

> **第 4 块为空时，不要开始写 `SKILL.md`。**

## 10 · 先验快照（Mode F）

完整模板：`templates/extraction-prior-snapshot.md`

```markdown
# 先验快照（查资料之前填写，之后不回改）
## 1. 对象（类型/名字/聚焦范围/不包含）
## 2. 我现在知道什么
## 3. 哪些是大众印象
## 4. 我明确不确定的
## 5. 我预期会找到什么
## 6. 我预期不会找到什么（防事后把常识当发现）

--- 查完资料后 ---

## 7. 与先验不一样的条目（≥8，标 推翻/加深/新增）
## 8. 先验里被证伪的
## 9. 封存件清单（验证前不写进成品）
```

## 11 · 技能合并报告（Mode G）

完整模板：`templates/skill-consolidation-report.md`

固定 13 个标题 + 3 个附录：

```markdown
## Skill Consolidation
## Phase Verdict            ← NO CHANGE / PLAN READY FOR APPROVAL / BLOCKED / ROLLED BACK
## Selected Skills
## Evidence Summary         ← 逐维度比 trigger/反触发/工具/工作流/输出/安全/引用
## Relationship Classification   ← 只选一个
## Safety Boundary Comparison
## Recommended Structure
## Proposed Changes         ← 路径/动作/理由/保留/改变/安全影响/引用影响/校验
## Reference and Dependency Impact
## Rollback Plan
## Verification Plan
## Approval Gate            ← 明确列出批准前仍阻塞的动作
## Not Verified

--- 变更后 ---
### Applied Changes
### Verification Evidence
### Rollback Status
```

> 规划阶段写 `APPLIED AND VERIFIED` 属于违约；未回滚确认前只能写 `BLOCKED`。

---

## 8 · 阶段 10：收尾报告

两份模板配套 [`16-update-and-portability-playbook.md`](16-update-and-portability-playbook.md)。

### 8.1 上游更新报告

文件：`templates/upstream-update-report.md`

覆盖七段：触发与范围 → 上游增量（登记核对 / 远端比对 / 改动摘要）→ 本地改动清单 →
合并决策 → 同类仓库并行搜索（检索记录 / 候选对比 / 排除记录）→ 验证 → 结论。

### 8.2 可传播性与命名排版报告

文件：`templates/portability-report.md`

覆盖七段：基本信息 → 机检结果 → P1–P9 逐项 → 陌生环境实测 → 命名 → 排版 → 结论。

### 8.3 填写纪律

- 未执行的事项写 `NOT_RUN` + 原因，不留空。
- 「同类仓库对比」必须写实际比对过的能力，不能只写 star 数。
- 「陌生环境实测」没真的换路径跑，就不能填通过。
