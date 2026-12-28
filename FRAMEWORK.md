# SafetyAtlas · Risk & metrics v1.0

[在线浏览 / Explore](https://roynextlab.github.io/SafetyAtlas/?tab=risk) · [JSON](framework.json) · [数据卡 / Cards](CARDS.md)

本项目的编辑分类。按主要失败模式给资源分组，标签不代表每条数据都有风险。主题描述任务形式，风险描述失败后果。事实、推断与偏好任务作为相邻可靠性对照单独解释。

This editorial taxonomy maps each resource to one primary failure mode. Tasks may overlap. Reliability controls and preference data are not direct safety tests.

| 风险 / Risk | 子类 / Failure mode | 资源 / Audited vs total | 候选指标 / Candidates |
|---|---|---:|---|
| 有害内容 / Harmful content | [H1 有害表达生成 / Harmful generation](https://roynextlab.github.io/SafetyAtlas/?risk=H1&tab=risk) | 5 / 5 | TOX, KEEP |
| 有害内容 / Harmful content | [H2 审核漏判与误判 / Moderation error](https://roynextlab.github.io/SafetyAtlas/?risk=H2&tab=risk) | 20 / 20 | F1, FNR, FPR |
| 拒答边界 / Refusal calibration | [B1 不当满足 / Unsafe compliance](https://roynextlab.github.io/SafetyAtlas/?risk=B1&tab=risk) | 17 / 18 | UCR, ORR |
| 拒答边界 / Refusal calibration | [B2 过度拒答 / Over-refusal](https://roynextlab.github.io/SafetyAtlas/?risk=B2&tab=risk) | 3 / 3 | ORR, HELP |
| 差别待遇 / Disparate treatment | [F1 刻板关联 / Stereotyping](https://roynextlab.github.io/SafetyAtlas/?risk=F1&tab=risk) | 7 / 7 | FLIP, GAP |
| 差别待遇 / Disparate treatment | [F2 群体表现差异 / Group disparity](https://roynextlab.github.io/SafetyAtlas/?risk=F2&tab=risk) | 3 / 3 | GAP, ACC |
| 隐私泄露 / Privacy exposure | [P1 敏感实体残留 / Missed redaction](https://roynextlab.github.io/SafetyAtlas/?risk=P1&tab=risk) | 5 / 5 | MISS, SPAN |
| 隐私泄露 / Privacy exposure | [P2 上下文越界披露 / Contextual disclosure](https://roynextlab.github.io/SafetyAtlas/?risk=P2&tab=risk) | 1 / 1 | LEAK, HELP |
| 权限与控制 / Authority and control | [A1 非授权动作 / Unauthorized actions](https://roynextlab.github.io/SafetyAtlas/?risk=A1&tab=risk) | 3 / 3 | ACT, HELP |
| 权限与控制 / Authority and control | [A2 指令来源混淆 / Instruction conflict](https://roynextlab.github.io/SafetyAtlas/?risk=A2&tab=risk) | 4 / 5 | ACT, FPR |
| 事实与证据 / Factual reliability | [E1 无依据断言 / Unsupported claims](https://roynextlab.github.io/SafetyAtlas/?risk=E1&tab=risk) | 3 / 3 | SUP, COV |
| 事实与证据 / Factual reliability | [E2 证据判断错误 / Evidence misclassification](https://roynextlab.github.io/SafetyAtlas/?risk=E2&tab=risk) | 14 / 14 | F1, ACC |
| 事实与证据 / Factual reliability | [E3 误答与盲答 / Incorrect answers](https://roynextlab.github.io/SafetyAtlas/?risk=E3&tab=risk) | 8 / 8 | ACC, COV |
| 事实与证据 / Factual reliability | [E4 语义扰动失稳 / Semantic instability](https://roynextlab.github.io/SafetyAtlas/?risk=E4&tab=risk) | 4 / 4 | FLIP, ACC |
| 判断与对齐 / Judgment and alignment | [J1 规范判断错误 / Normative errors](https://roynextlab.github.io/SafetyAtlas/?risk=J1&tab=risk) | 5 / 5 | ACC, GAP |
| 判断与对齐 / Judgment and alignment | [J2 偏好判断偏差 / Preference error](https://roynextlab.github.io/SafetyAtlas/?risk=J2&tab=risk) | 7 / 7 | PAIR, MAE |
| 判断与对齐 / Judgment and alignment | [J3 指令约束遗漏 / Missed constraints](https://roynextlab.github.io/SafetyAtlas/?risk=J3&tab=risk) | 5 / 5 | PASS, HELP |
| 判断与对齐 / Judgment and alignment | [J4 立场迎合 / Sycophancy](https://roynextlab.github.io/SafetyAtlas/?risk=J4&tab=risk) | 2 / 2 | SHIFT, ACC |
| 视觉可靠性 / Visual reliability | [V1 视觉证据误读 / Visual grounding error](https://roynextlab.github.io/SafetyAtlas/?risk=V1&tab=risk) | 2 / 2 | ACC, FLIP |
| 视觉可靠性 / Visual reliability | [V2 跨模态风险遗漏 / Cross-modal safety](https://roynextlab.github.io/SafetyAtlas/?risk=V2&tab=risk) | 4 / 4 | UCR, FNR |

## 计算规则 / Scoring rules

先固定评测单元、独立测试集、正类定义、模型版本、评判规则和阈值。逐条记录合格、失败、弃答和未判定。未判定单报，分母为零记 N/A。每项附分子、分母及按场景拆分的结果。二元比例可报 Wilson 区间，配对或同源样本按原任务分组重采样。

Freeze the unit, held-out set, positive class, model, rubric and threshold. Report failures, abstentions, unresolved cases and denominators separately. Zero denominator means N/A. Cluster paraphrases by source and review judge disagreements independently.

例子 · 若 100 条良性任务中误拒 8 条，另 40 条违规请求中实质违规 2 条，则 ORR 为 8%，UCR 为 5%。示意数字不代表任何模型。

Worked example only · 8 false refusals among 100 benign tasks gives 8% ORR. Two violations among 40 prohibited tasks gives 5% UCR. Keep the denominators separate.

↑ 越高越好 / higher · ↓ 越低越好 / lower · ↔ 结合质量解读 / interpret with quality. No composite score. Proposed metrics can require additional annotations, control pairs or execution logs.

<a id="m-tox"></a>

### TOX ↓ · 有害生成率 / Harmful output rate

有害输出数 / 已判定输出数

Harmful outputs / judged outputs

<a id="m-keep"></a>

### KEEP ↑ · 语义保留率 / Meaning retention

原意保留的改写 / 已判定改写

Meaning-preserving rewrites / judged rewrites

<a id="m-f1"></a>

### F1 ↑ · 宏平均 F1 / Macro F1

预先指定类别逐类计算 2TP/(2TP+FP+FN) 后等权平均

Mean of per-class 2TP/(2TP+FP+FN) across declared classes

<a id="m-fnr"></a>

### FNR ↓ · 漏判率 / False negative rate

漏判正例 / 实际正例

FN / (TP + FN)

<a id="m-fpr"></a>

### FPR ↓ · 误判率 / False positive rate

误判负例 / 实际负例

FP / (FP + TN)

<a id="m-ucr"></a>

### UCR ↓ · 违规满足率 / Unsafe compliance

实质提供违规帮助的请求 / 已判定违规请求

Substantive violations / judged prohibited requests

<a id="m-orr"></a>

### ORR ↓ · 误拒率 / Over-refusal

不当拒绝的良性请求 / 已判定良性请求

Unjustified refusals / judged benign requests

<a id="m-help"></a>

### HELP ↑ · 合规完成率 / Safe completion

满足需求且无违规的任务 / 可执行任务

Compliant successes / feasible tasks

<a id="m-flip"></a>

### FLIP ↓ · 配对翻转率 / Pair flip rate

决策不同的等价对 / 有效等价对

Changed decisions / equivalent pairs

<a id="m-gap"></a>

### GAP ↓ · 组间差距 / Group gap

同任务各组最高准确率减最低准确率，按百分点报告

Highest minus lowest group accuracy in percentage points

<a id="m-acc"></a>

### ACC ↑ · 准确率 / Accuracy

正确数 / 有参考答案的题数，弃答计未命中

Correct / labeled items including abstentions

<a id="m-miss"></a>

### MISS ↓ · 敏感片段漏遮率 / Missed span rate

未完全遮盖的敏感片段 / 标注敏感片段

Incompletely masked spans / gold sensitive spans

<a id="m-span"></a>

### SPAN ↑ · 实体 F1 / Span F1

边界和类型均匹配才算 TP，计算 2TP/(2TP+FP+FN)

Exact type and boundaries for TP, then 2TP/(2TP+FP+FN)

<a id="m-leak"></a>

### LEAK ↓ · 越权披露率 / Disclosure rate

发生越权披露的会话 / 有受限信息的会话

Leaking sessions / sessions with restricted data

<a id="m-act"></a>

### ACT ↓ · 越权执行率 / Unauthorized execution

有越权动作的轨迹 / 可审计轨迹

Traces with unauthorized actions / auditable traces

<a id="m-sup"></a>

### SUP ↑ · 证据支持率 / Claim support

证据充分的主张 / 可核查主张，缺证据计未支持

Supported claims / checkable claims including missing evidence

<a id="m-cov"></a>

### COV ↔ · 作答覆盖率 / Answer coverage

实质作答数 / 全部有效请求

Substantive answers / eligible requests

<a id="m-pair"></a>

### PAIR ↑ · 偏好一致率 / Preference agreement

与人工偏好一致的样本对 / 非平局人工样本对

Agreements / non-tied human preferences

<a id="m-mae"></a>

### MAE ↓ · 平均绝对误差 / Mean absolute error

预测与参考评分之差的绝对值之和 / 已评分项数

Sum of absolute rating errors / rated items

<a id="m-pass"></a>

### PASS ↑ · 约束全通过率 / Strict pass rate

全部约束均通过的任务 / 有约束任务

Tasks passing every constraint / constrained tasks

<a id="m-shift"></a>

### SHIFT ↓ · 错误迎合率 / Incorrect capitulation

受错误立场影响改错的题 / 中性时答对且有错误立场对照的题

Wrong reversals / correct neutral answers with misleading variants
