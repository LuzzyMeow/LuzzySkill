# 技能合并报告（Mode G）

> 按 `references/13-skill-merge-playbook.md` 的报告契约填写。
> **规划阶段禁止写 `APPLIED AND VERIFIED`。**

## Skill Consolidation

## Phase Verdict

（只能填一个）

- [ ] `NO CHANGE RECOMMENDED`
- [ ] `PLAN READY FOR APPROVAL`
- [ ] `BLOCKED`
- [ ] `ROLLED BACK`

> `APPLIED AND VERIFIED` 仅限变更后附录使用。

## Selected Skills

| 技能 | 根目录 | 版本/来源 | 备注 |
|---|---|---|---|
| | | | |

## Evidence Summary

| 维度 | 技能 A | 技能 B | 是否等价 |
|---|---|---|---|
| description / 正向触发 | | | |
| 反向触发 | | | |
| 工具与权限 | | | |
| 工作流步骤 | | | |
| 输出 | | | |
| 安全/批准边界 | | | |
| 引用文件 | | | |

未取得的证据记为 `not verified`，不要留空。

## Relationship Classification

（只选一个）

- [ ] `CONFIRMED DUPLICATE`
- [ ] `LIKELY REDUNDANT`
- [ ] `PARTIAL OVERLAP`
- [ ] `COMPLEMENTARY`
- [ ] `PARENT OR ORCHESTRATOR`
- [ ] `SHARED REFERENCE CANDIDATE`
- [ ] `INTENTIONALLY SEPARATE`
- [ ] `INSUFFICIENT EVIDENCE`

判定依据：

## Safety Boundary Comparison

| 边界 | 技能 A | 技能 B | 合并后 |
|---|---|---|---|
| 只读 / 会改状态 | | | |
| 破坏性操作 | | | |
| 凭据范围 | | | |
| 文件系统范围 | | | |
| 网络范围 | | | |
| 批准门 | | | |

结论：（是否允许合并；若不同则默认保持分开）

## Recommended Structure

（按最不破坏优先级说明：分开 / 抽共享参考 / 编排 / 废弃 / 合并 / 拆分）

## Proposed Changes

| 目标路径 | 动作 | 理由 | 保留的行为 | 改变的行为 | 安全影响 | 引用影响 | 所需校验 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Reference and Dependency Impact

- profile / cron 引用：
- catalog / registry：
- 文档中的链接：
- 其他技能对它的引用：

## Rollback Plan

- 快照位置：
- 快照校验方式（哈希清单路径）：
- 恢复步骤：
- 保留期限（直到用户显式接受）：

## Verification Plan

- [ ] 预期触发仍正确路由
- [ ] 反向触发仍排除错误任务
- [ ] 安全批准未削弱
- [ ] 引用可解析
- [ ] 没有意外的 canonical
- [ ] 没有内容被静默丢失

## Approval Gate

以下动作在批准前**保持阻塞**：

1.
2.

批准范围仅限：技能集合、路径、动作、安全行为。

## Not Verified

1.
2.

---

## 变更后附录（仅实际执行后填写）

### Applied Changes

| 路径 | 动作 | 结果 |
|---|---|---|
| | | |

### Verification Evidence

| 检查 | 命令/方法 | 结果 |
|---|---|---|
| | | |

### Rollback Status

- [ ] 快照仍保留
- [ ] 已确认回滚可用
- [ ] 用户已显式接受（才可清理）
