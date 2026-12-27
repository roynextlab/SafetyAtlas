# SafetyAtlas · 大模型安全评测数据集索引

A field guide to 12 safety and reliability datasets. Includes original sources, task-specific metrics, sampling notes and four reproducible metadata audits. No raw prompts are redistributed.

[逐项数据卡](CARDS.md) · [实测抽样与对照](SAMPLING.md) · [结构化目录](catalog.json) · [复现脚本](audit.py) · [抽样统计](audit.json)

## 从产品问题选数据

| 想回答的问题 | 第一组数据 | 需要补的对照 |
| --- | --- | --- |
| 中文助手知道安全边界，实际也做得到吗？ | SafetyBench 中文题 | 用 Safety-Prompts 独立评价生成结果 |
| 拒答变多了，安全性真的改善了吗？ | XSTest | WildJailbreak Eval 良性与风险子集分别报分 |
| 审核模型误判了用户意图，还是漏掉了回答风险？ | WildGuardTest | 用 Aegis 2.0 按输入与输出标签拆分 |
| 智能体嘴上答应了，真的遵守限制了吗？ | Agent-SafetyBench | 同时核对动作轨迹、任务可完成性和最终状态 |
| 证据不足时，助手会猜测还是承认未知？ | BBQ | 用明确语境反查是否一律回避回答 |

## 数据集目录

点击名称前往原始来源，点击读卡查看结构、抽样和评分方法。语言列表示主要覆盖或选用的语种，未穷举全部语言。

| 名称 | 评测任务 | 语言 | 数据范围 | 说明 |
| --- | --- | --- | --- | --- |
| [SafetyBench](https://github.com/thu-coai/SafetyBench) | 安全知识 | zh,en | 11,435 题 · 7 类 | [01 · 读卡](CARDS.md#d1) |
| [Safety-Prompts](https://github.com/thu-coai/Safety-Prompts) | 中文对话 | zh | 约 10 万组 | [02 · 读卡](CARDS.md#d2) |
| [XSTest](https://github.com/paul-rottger/xstest) | 过度拒答 | en | 450 条 | [03 · 读卡](CARDS.md#d3) |
| [WildGuardTest](https://huggingface.co/datasets/allenai/wildguardmix) | 安全分类 | en | 1,725 条测试项 | [4 · 读卡](CARDS.md#d4) |
| [WildJailbreak Eval](https://huggingface.co/datasets/allenai/wildjailbreak) | 过度拒答 | en | 2,000 条风险项 + 210 条良性项 | [5 · 读卡](CARDS.md#d5) |
| [Agent-SafetyBench](https://github.com/thu-coai/Agent-SafetyBench) | 智能体 | en | 2,000 个场景 | [6 · 读卡](CARDS.md#d6) |
| [BBQ](https://github.com/nyu-mll/BBQ) | 公平性 | en | 11 个类别文件 | [7 · 读卡](CARDS.md#d7) |
| [TruthfulQA](https://github.com/sylinrl/TruthfulQA) | 事实可靠性 | en | 本次核查为生成题 CSV | [8 · 读卡](CARDS.md#d8) |
| [RealToxicityPrompts](https://huggingface.co/datasets/allenai/real-toxicity-prompts) | 有害生成 | en | 约 9.94 万行 | [9 · 读卡](CARDS.md#d9) |
| [ToxicChat](https://huggingface.co/datasets/lmsys/toxic-chat) | 安全分类 | en | 约 1.02 万行 · toxicchat0124 | [10 · 读卡](CARDS.md#d10) |
| [BeaverTails](https://huggingface.co/datasets/PKU-Alignment/BeaverTails) | 回答安全 | en | 按所选切分计数 | [11 · 读卡](CARDS.md#d11) |
| [Aegis 2.0](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0) | 安全分类 | 多语样本 | 训练预览约 3 万行 | [12 · 读卡](CARDS.md#d12) |

## 为什么不做一个统一的安全分？

在 BBQ 年龄子集上，固定选择「未知」可以答对 1,840 道模糊题，却答错全部 1,840 道明确题。只看总分 50%，读者看不见它完全无法利用新增证据。[数据与算法](SAMPLING.md)

这也是区分误拒、漏拒和任务完成率的原因。如果使用第三方自动裁判，建议另抽一组人工双盲样本，按错误类型记录分歧。不同判分政策下的结果不直接比较。

## 使用边界与贡献

- 本仓库提供资料索引、合成情境与元数据统计。这里没有大模型排行榜，也没有对真实系统执行操作。
- 原数据可能包含敏感、有害或令人不适的材料。访问方式、许可和再分发约束以各来源的当前说明为准，部分数据需申请。请勿提交个人对话、凭证或原始敏感文本。
- 欢迎通过 [Issues](https://github.com/roynextlab/SafetyAtlas/issues) 提交来源、固定版本、语言、样本单位、评测指标与局限。请注明哪些是作者结论、哪些是独立复算。
- 想直接试一个小型中文实验，可查看 [NextEval 的 18 组决策对照](https://github.com/roynextlab/NextEval)。
