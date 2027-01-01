---
name: deterministic-checks
description: Use when the same agent mistake keeps recurring, when corrections and lessons are piling up as prose rules in AGENTS.md / memory / skills, or when deciding whether a rule should become a script, lint, test or gate instead of another paragraph. 同一错误反复发生、教训越积越厚、或要判断一条规则该不该变成确定性检查时使用。
allowed-tools: Bash, Read, Write, Edit
license: MIT
metadata:
  when_not_to_use: 一次性事实记录、纯语义判断（如内容质量、角色归属）不适用——那类只能留散文
  output: 纠正沉淀清单（A/B/C 分类与分母）+ 已实现的确定性检查脚本与挂载点
  compatibility: 需 Bash 与 Python 3.9+；GitHub 类检查优先 gh CLI，无 gh 时可用 GITHUB_TOKEN
---

# 确定性检查（纠正沉淀）

**一句话：每次纠正 Agent，都优先变成一条确定性检查，而不是多写一行提示词。**

为什么：散文规则靠模型自觉遵守，压力下最先被跳过；检查脚本不讲情面——不合格就退出非 0。实测盘点过一份 104 条教训的清单：真沉淀成检查的只有 16 条，其余 61 条可代码化却一直以散文躺着。倒金字塔是倒的，这就是要修的。

## 倒金字塔分层

约束从硬到软，越靠上越可靠，新纠正优先往上层放：

| 层 | 形态 | 例 |
|---|---|---|
| 1 确定性约束 | 类型、lint、schema、API 设计、权限 | 短 SHA 直接被校验脚本拒绝 |
| 2 运行时与形式化验证 | 测试、回读核对、状态机、幂等键 | 推送后回读 head，不匹配就停 |
| 3 散文规则 | skills、AGENTS.md、记忆条目 | "合 PR 前想清楚 base"——只能提醒，不能拦截 |

第 3 层不是没用：语义判断（这段话得不得体、这个人是什么角色）沉淀不下去，硬做成检查只会误报。分层的意义是**先问能不能上移**，而不是全部上移。

## 步骤

1. **盘点**：把现有教训来源（AGENTS.md、记忆规则段、verify 类技能）逐条编号，带分母。用 `templates/correction-inventory.md`。
2. **分类**：每条标 A / B / C——
   - **A 已是确定性检查**：注明脚本或守护在哪；
   - **B 可代码化未做**：给出检查形态（脚本 / lint / CI / 钩子）与估时；
   - **C 只能散文**：写明为什么（事实记录或判断层）。
3. **排序实现**：B 类按收益/成本排序，先做高频翻车、检查面清晰的。每条检查只读、正反例实测、退出码明确（0 通过 / 1 不通过 / 2 取不到数据）。
4. **挂载**：检查写完不算完——挂到动作发生前（合 PR 前、派活前、写文件前），写进项目 AGENTS.md 或 CI；检查不过先修再继续，不许跳过。
5. **回写计数**：清单更新 A/B/C 计数，B→A 的条数就是这轮的收益。以后每新增一条教训，先问"这条能变成检查吗"，能就直接写检查，散文只留一句指针。

## 自带检查脚本

`scripts/` 下 11 个通用检查（纯标准库，只读）。GitHub 类优先 `gh` CLI，未装 gh 时读 `GITHUB_TOKEN` 走 REST；owner/repo 一律参数传入，无硬编码。

| 脚本 | 拦什么 | 挂载点 |
|---|---|---|
| `check_pr_base.py <owner/repo> <PR号> [期望base]` | 合进非目标分支、合了不进 main | 合 PR 前 |
| `check_dup_pr.py <owner/repo> <issue号>` | 派活前已有 open/已合并 PR 重复做 | 派活前 |
| `check_merged.py <owner/repo> <PR号>` | 用不可信的 merged 字段判合并 | 判合并时 |
| `check_head_after_push.py <owner/repo> <PR号> <期望sha>` | 推送没生效却开始轮询 | 推送后立即 |
| `check_sha40.py <sha...> / --file <文件>` | Git API 传短 SHA 被拒 | 写 API 脚本前 |
| `check_shell_url.py <脚本>` | URL 未引号含 `&`、search 查询未编码 `<>` | 写脚本前 |
| `check_body_output.py <body> <output> / --script <脚本>` | 请求体与重定向输出同名被截空 | 写脚本前 |
| `check_unicode.py <文件> <期望字符串...>` | 特殊符号被编辑工具吞掉 | 写文件后 |
| `check_safe_shared.py diff/anchor ...` | 共享文件编辑误删邻行、锚点截断 | 改共享文件前后 |
| `check_numbering.py <起> <止> <已报...> / --file` | 状态汇报编号漏报 | 汇报前 |
| `check_cli_profile.py <脚本> [--command <命令>]` | 多租户 CLI 未带 `--profile` 切错环境 | 写脚本前 |

```bash
python3 scripts/check_pr_base.py example-org/example-repo 42
python3 scripts/check_dup_pr.py example-org/example-repo 17
python3 scripts/check_sha40.py --file scripts/push.py
```

## 反模式

| 反模式 | 为什么错 |
|---|---|
| "这次记住了，下次不会犯" | 散文记忆在压力下最先失效；同类错误第二次出现就该变检查 |
| 把语义判断硬做成关键词检查 | 误报会训练所有人无视检查，整条质检线报废 |
| 检查只写不挂载 | 没人跑的检查等于没有；挂载点写进流程才算沉淀 |
| 检查取不到数据时默认通过 | 必须退出 2 并明说取不到，静默通过比没有检查更危险 |
| 清单只报做了几条、不报分母 | 没有分母就不知道还剩多少散文在裸奔 |

## 红线

- 检查脚本只读：不顺手"修复"、不写生产状态；修复是另一个动作，过 `oltp-action-safety`。
- 不把组织、人员、客户、内部仓库名硬编码进检查；参数化，示例用虚构对象。
- C 类（判断层）不硬上检查；宁可留散文并写明原因。

## 简洁输出规范

人类可读输出遵循三段式：**结论**（一句话，≤50 字）/ **关键信息**（≤5 条，每条 ≤30 字）/ **详情**（折叠，需要时展开）。`--json`、退出码、机器协议逐字节不动。
全量输出：`LIVEPOWERS_VERBOSE=1 <命令>`（临时）；`<LIVEPOWERS_HOME>/config.yaml` 写 `verbose: true`（持久）。
- 各检查脚本结论行：首行 `OK ...` 或 `FAIL ...`，退出码 0/1/2 语义见脚本头注释，不随简洁模式变化。
- 清单汇报三段式：结论给 A/B/C 计数与分母，关键信息给本轮 B→A 条数，详情折叠逐条清单。
