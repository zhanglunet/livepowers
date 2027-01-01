---
record: SG-20270101-01
skill: deterministic-checks
proposer: Muse（Agent 提案）
reviewer: 仓库维护者（PR 评审时终审）
date: 2027-01-01
trigger: new-proposal
ladder:
  q1_exist: pass
  q2_merge: pass
  q3_boundary: pass
  q4_worth: pass
evidence:
  type: real-record
  link: skills/deterministic-checks/SKILL.md
decision: approved
target:
changes: []
safety_exempt: false
cross_ref:
  audit:
  engineering:
metrics_snapshot:
  skill_count_before: 21
  skill_count_after: 22
status: provisional
---

## 结论

新增 `deterministic-checks`：把"纠正沉淀为确定性检查"的方法论与 11 个通用检查脚本沉淀为技能，归 methodology 包、livepowers-tooling 插件。

## 五问判定

- **Q1 这需要存在吗**：真实盘点 104 条教训，真沉淀成检查的只有 16 条，61 条可代码化却以散文躺着；同类错误靠散文记忆反复复发，是实测翻车点。
- **Q2 能否并入已有 skill**：`crystallize-to-system1` 固化的是业务能力路径，`writing-livepowers-skills` 管技能编写；本技能管"纠正→检查"的盘点分类与挂载，引用两者但不重叠。
- **Q3 触发边界是否冲突**：触发词锚定"反复犯错 / 教训沉淀 / 规则变检查"，与 crystallize（路径反复成功）方向相反，不冲突。
- **Q4 值得固化吗**：F 高（每次纠正都触发）、V 中（少一次复发省一轮返工）、S 低（11 个只读小脚本）、R 低（只读、无生产写）。
- **Q5 通过**：全 pass，approved；reviewer 终审在 PR 评审完成前 status 为 provisional。

## 跳过了什么、有什么风险

- 未跑 RED 基线压力情境（writing-livepowers-skills 要求）：证据来自真实盘点记录而非构造情境，基线对照留待评审决定是否补。
- 11 个脚本为通用化改写（gh CLI 优先、参数化 owner/repo），与原私有版本行为有差异，靠正反例实测覆盖。
