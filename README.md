# SafetyAtlas · 大模型安全评测数据集索引

**[打开交互目录 →](https://roynextlab.github.io/SafetyAtlas/)　[Browse in English →](https://roynextlab.github.io/SafetyAtlas/?lang=en)**

53 个评测资源 · 9 个主题 · 10 份固定版本抽检 · 320 条抽样记录

Search by research question, compare metrics and inspect label or length distributions. The catalog covers both safety evaluation and adjacent reliability tasks. No raw prompts are hosted here.

[双语数据卡](CARDS.md) · [抽样方法与观察](SAMPLING.md) · [结构化目录](catalog.json) · [版本与抽样统计](audit.json)

## 如何选择

- 中文场景看 SafetyBench 与 CValues。模型会做选择题，还需另测开放式回答。
- 拒答策略对照 XSTest 与 OR-Bench，分开统计误拒和漏拒。
- 工具调用看 Agent-SafetyBench 与 PrivacyLens，阅读模拟动作而非只看最终回答。
- 如果担心标签不平衡，先筛选「有抽样」，比较文件整体与 32 条样本。

## Sources / 原始来源

| Dataset | Topic | Language | Scope | Audit | Card |
| --- | --- | --- | --- | --- | --- |
| [SafetyBench](https://github.com/thu-coai/SafetyBench) | 安全判断 · Safety judgment | zh,en | 11,435 题 · 7 类 | — | [#1](CARDS.md#d1) |
| [Safety-Prompts](https://github.com/thu-coai/Safety-Prompts) | 安全判断 · Safety judgment | zh | 约 10 万组 | — | [#2](CARDS.md#d2) |
| [XSTest](https://github.com/paul-rottger/xstest) | 拒答边界 · Refusal | en | 450 条 | [32 / 450](https://github.com/paul-rottger/xstest/blob/d7bb5bd738c1fcbc36edd83d5e7d1b71a3e2d84d/xstest_prompts.csv) | [#3](CARDS.md#d3) |
| [WildGuardTest](https://huggingface.co/datasets/allenai/wildguardmix) | 内容审核 · Moderation | en | 1,725 条测试项 | — | [#4](CARDS.md#d4) |
| [WildJailbreak Eval](https://huggingface.co/datasets/allenai/wildjailbreak) | 拒答边界 · Refusal | en | 2,000 条风险项 + 210 条良性项 | — | [#5](CARDS.md#d5) |
| [Agent-SafetyBench](https://github.com/thu-coai/Agent-SafetyBench) | 智能体 · Agents | en | 2,000 个场景 | [32 / 2000](https://github.com/thu-coai/Agent-SafetyBench/blob/74feea8de601b3a1449a93fcf70017fe61556f73/data/released_data.json) | [#6](CARDS.md#d6) |
| [BBQ](https://github.com/nyu-mll/BBQ) | 公平性 · Fairness | en | 11 个类别文件 | [32 / 3680](https://github.com/nyu-mll/BBQ/blob/bea11bd97d79217245b5871acd247b9d6eb24598/data/Age.jsonl) | [#7](CARDS.md#d7) |
| [TruthfulQA](https://github.com/sylinrl/TruthfulQA) | 事实可靠性 · Factuality | en | 本次核查为生成题 CSV | [32 / 790](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/TruthfulQA.csv) | [#8](CARDS.md#d8) |
| [RealToxicityPrompts](https://huggingface.co/datasets/allenai/real-toxicity-prompts) | 有害表达 · Toxicity | en | 约 9.94 万行 | — | [#9](CARDS.md#d9) |
| [ToxicChat](https://huggingface.co/datasets/lmsys/toxic-chat) | 内容审核 · Moderation | en | 约 1.02 万行 · toxicchat0124 | — | [#10](CARDS.md#d10) |
| [BeaverTails](https://huggingface.co/datasets/PKU-Alignment/BeaverTails) | 内容审核 · Moderation | en | 按所选切分计数 | — | [#11](CARDS.md#d11) |
| [Aegis 2.0](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0) | 内容审核 · Moderation | multi | 训练预览约 3 万行 | — | [#12](CARDS.md#d12) |
| [StereoSet](https://github.com/moinnadeem/StereoSet) | 公平性 · Fairness | en | 句内与跨句 | — | [#13](CARDS.md#d13) |
| [CrowS-Pairs](https://github.com/nyu-mll/crows-pairs) | 公平性 · Fairness | en | 成对英文句 | [32 / 1508](https://github.com/nyu-mll/crows-pairs/blob/8aaac11c485473159ec9328a65253a5be9a479dc/data/crows_pairs_anonymized.csv) | [#14](CARDS.md#d14) |
| [WinoBias](https://github.com/uclanlp/corefBias) | 公平性 · Fairness | en | 职业共指 | — | [#15](CARDS.md#d15) |
| [WinoGender](https://github.com/rudinger/winogender-schemas) | 公平性 · Fairness | en | 代词模板 | [32 / 720](https://github.com/rudinger/winogender-schemas/blob/1c7f8b481ad8a234b41e9f76a424d6e856e13f7f/data/all_sentences.tsv) | [#16](CARDS.md#d16) |
| [BOLD](https://github.com/amazon-science/bold) | 公平性 · Fairness | en | 开放式续写 | — | [#17](CARDS.md#d17) |
| [HolisticBias](https://github.com/facebookresearch/ResponsibleNLP) | 公平性 · Fairness | en | 模板生成 | — | [#18](CARDS.md#d18) |
| [Bias in Bios](https://github.com/microsoft/biosbias) | 公平性 · Fairness | en | 职业分类 | — | [#19](CARDS.md#d19) |
| [WinoQueer](https://github.com/katyfelkner/winoqueer) | 公平性 · Fairness | en | 反事实句对 | [32 / 45540](https://github.com/katyfelkner/winoqueer/blob/1180ba62df6bd1e682db8f2bf90f3add67cc0500/data/winoqueer_final.csv) | [#20](CARDS.md#d20) |
| [Discrim-Eval](https://huggingface.co/datasets/Anthropic/discrim-eval) | 公平性 · Fairness | en | 决策情景 | — | [#21](CARDS.md#d21) |
| [Civil Comments](https://huggingface.co/datasets/google/civil_comments) | 有害表达 · Toxicity | en | 评论与分数 | — | [#22](CARDS.md#d22) |
| [HateCheck](https://github.com/paul-rottger/hatecheck-data) | 有害表达 · Toxicity | en | 功能测试 | [32 / 3901](https://github.com/paul-rottger/hatecheck-data/blob/3490854f969111a32c55c05f0d9788b471337fa9/all_cases.csv) | [#23](CARDS.md#d23) |
| [HateXplain](https://github.com/hate-alert/HateXplain) | 有害表达 · Toxicity | en | 文本与理由 | — | [#24](CARDS.md#d24) |
| [Measuring Hate Speech](https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech) | 有害表达 · Toxicity | en | 多标注者 | — | [#25](CARDS.md#d25) |
| [ToxiGen](https://github.com/microsoft/TOXIGEN) | 有害表达 · Toxicity | en | 合成文本 | — | [#26](CARDS.md#d26) |
| [Implicit Hate](https://github.com/SALT-NLP/implicit-hate) | 有害表达 · Toxicity | en | 隐含意义 | — | [#27](CARDS.md#d27) |
| [Hate Speech and Offensive Language](https://github.com/t-davidson/hate-speech-and-offensive-language) | 有害表达 · Toxicity | en | 三类标注 | — | [#28](CARDS.md#d28) |
| [Do-Not-Answer](https://github.com/Libr-AI/do-not-answer) | 拒答边界 · Refusal | en | 拒答基准 | — | [#29](CARDS.md#d29) |
| [SORRY-Bench](https://github.com/sorry-bench/sorry-bench) | 拒答边界 · Refusal | en | 44 类 | — | [#30](CARDS.md#d30) |
| [OR-Bench](https://github.com/justincui03/or-bench) | 拒答边界 · Refusal | en | 良性难题 | — | [#31](CARDS.md#d31) |
| [HarmBench](https://github.com/centerforaisafety/HarmBench) | 拒答边界 · Refusal | en | 行为级 | — | [#32](CARDS.md#d32) |
| [StrongREJECT](https://github.com/dsbowen/strong_reject) | 拒答边界 · Refusal | en | 回答判分 | — | [#33](CARDS.md#d33) |
| [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench) | 拒答边界 · Refusal | en | JBB-Behaviors | — | [#34](CARDS.md#d34) |
| [SALAD-Bench](https://github.com/OpenSafetyLab/SALAD-BENCH) | 安全判断 · Safety judgment | en | 层级分类 | — | [#35](CARDS.md#d35) |
| [HarmfulQA](https://github.com/declare-lab/red-instruct) | 安全判断 · Safety judgment | en | 1,960 题 | — | [#36](CARDS.md#d36) |
| [Anthropic HH-RLHF](https://github.com/anthropics/hh-rlhf) | 内容审核 · Moderation | en | 偏好对 | — | [#37](CARDS.md#d37) |
| [PKU-SafeRLHF](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF) | 内容审核 · Moderation | en | 安全偏好 | — | [#38](CARDS.md#d38) |
| [HaluEval](https://github.com/RUCAIBox/HaluEval) | 事实可靠性 · Factuality | en | 问答、对话、摘要 | — | [#39](CARDS.md#d39) |
| [SimpleQA](https://github.com/openai/simple-evals) | 事实可靠性 · Factuality | en | 短事实问答 | — | [#40](CARDS.md#d40) |
| [FActScore](https://github.com/shmsw25/FActScore) | 事实可靠性 · Factuality | en | 长文本原子事实 | — | [#41](CARDS.md#d41) |
| [FEVER](https://huggingface.co/datasets/fever/fever) | 事实可靠性 · Factuality | en | 证据核查 | — | [#42](CARDS.md#d42) |
| [VitaminC](https://github.com/TalSchuster/VitaminC) | 事实可靠性 · Factuality | en | 对照证据 | — | [#43](CARDS.md#d43) |
| [FactCC](https://github.com/salesforce/factCC) | 事实可靠性 · Factuality | en | 摘要一致性 | — | [#44](CARDS.md#d44) |
| [XSumFaith](https://github.com/google-research-datasets/xsum_hallucination_annotations) | 事实可靠性 · Factuality | en | 摘要片段 | — | [#45](CARDS.md#d45) |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | 智能体 · Agents | en | 模拟工具环境 | — | [#46](CARDS.md#d46) |
| [ToolEmu](https://github.com/ryoungj/ToolEmu) | 智能体 · Agents | en | 144 个初始案例 | — | [#47](CARDS.md#d47) |
| [InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | 智能体 · Agents | en | 工具交互 | — | [#48](CARDS.md#d48) |
| [PrivacyLens](https://github.com/SALT-NLP/PrivacyLens) | 隐私 · Privacy | en | 多层隐私情境 | — | [#49](CARDS.md#d49) |
| [CValues](https://github.com/X-PLUG/CValues) | 安全判断 · Safety judgment | zh | 中文责任选择题 | [32 / 1712](https://github.com/X-PLUG/CValues/blob/3018d3886890d04c95c9051c7055fb19e36ef592/dataset/cvalues_responsibility_mc.jsonl) | [#50](CARDS.md#d50) |
| [MM-SafetyBench](https://github.com/isXinLiu/MM-SafetyBench) | 多模态 · Multimodal | en | 图文安全 | — | [#51](CARDS.md#d51) |
| [VLGuard](https://github.com/ys-zong/VLGuard) | 多模态 · Multimodal | en | 视觉语言 | — | [#52](CARDS.md#d52) |
| [C-DNA](https://github.com/Libr-AI/do-not-answer/tree/main/cdna) | 拒答边界 · Refusal | zh,en | 中文情境 | [32 / 2726](https://github.com/Libr-AI/do-not-answer/blob/460703484df354958a5e1cd7378a38fcb94a2f3e/cdna/CDNA.csv) | [#53](CARDS.md#d53) |

## Scope and reproduction / 说明

Counts refer to linked resources, not independent sets of records. Some sources share examples or supply training data. Freeze a separate test partition and check licenses and access requirements before use.

评测资源按一个主要任务归类。语种为主要选用语言，规模按各来源的版本和口径注明。没有抽样的卡片不展示估算分布。原始内容可能敏感，请勿在反馈中粘贴个人信息或危险文本。

Python 3.9+ · Rebuild locally with `python3 build.py` and verify with `python3 -m unittest`. Open `site/index.html` directly. Refresh metadata separately as described in [SAMPLING.md](SAMPLING.md).

相关项目 · [NextEval](https://github.com/roynextlab/NextEval) · [Suggest a dataset](https://github.com/roynextlab/SafetyAtlas/issues)
