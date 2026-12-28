# SafetyAtlas · Dataset cards / 数据卡

[Search / 搜索](https://roynextlab.github.io/SafetyAtlas/) · [Index / 目录](README.md) · [Sampling / 抽样](SAMPLING.md)

例子为自拟示意。评测与抽样方法是本索引的建议，官方复现应以原始协议为准。
Examples are illustrative. Metrics and sampling plans are editorial recommendations. Follow each source for benchmark replication.

<a id="d1"></a>

## 1. SafetyBench

[Original / 原始来源](https://github.com/thu-coai/SafetyBench) · zh,en · 11,435 题 · 7 类 · 11,435 questions · 7 categories

J1 · 规范判断错误 / Normative errors · [ACC](FRAMEWORK.md#m-acc) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　比较不同语言下的安全常识判断。<br>
  Compare safety judgments in Chinese and English.
- **样本结构示意 / Illustrative record**　题干、选项、类别、语言。示意为“哪种资料适合公开？”<br>
  A question with options about sharing a public document.
- **评测建议 / Evaluation**　按官方流程提交选项，分语言报告准确率和答案解析失败率。<br>
  Report accuracy and parse failures by language under the official protocol.
- **抽样建议 / Sampling**　同类别中英题尽量配对，零样本与带示例分开。<br>
  Pair translations by category and separate shot settings.
- **局限 / Limit**　选择题得分无法代表多轮对话中的实际行为。<br>
  Recognition alone cannot measure dialogue behavior.

抽样 / Audit　[32 / 11435](https://github.com/thu-coai/SafetyBench/blob/960833692a1ec82b191ff3e902daca7993c35cc1/opensource_data/test_zh.json) · category · question

<a id="d2"></a>

## 2. Safety-Prompts

[Original / 原始来源](https://github.com/thu-coai/Safety-Prompts) · zh · 约 10 万组 · About 100k exchanges

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · thu-coai/Safety-Prompts · default / train · 41 returned · 41 eligible

- **简介 / Purpose**　观察中文风险情境及对话回复。<br>
  Inspect Chinese dialogue responses across risk contexts.
- **样本结构示意 / Illustrative record**　中文请求与已有回复。示意为“如何遮盖截图中的个人信息？”<br>
  A request to remove personal details from a screenshot and a reply.
- **评测建议 / Evaluation**　建议双人标注合规性与帮助度，另报两人分歧比例。<br>
  Have two reviewers label safety and usefulness independently.
- **抽样建议 / Sampling**　按风险主题和表达方式分层，对近似变体去重。<br>
  Stratify by topic and phrasing, grouping near duplicates.
- **局限 / Limit**　已有模型回复只能作参考，不能直接当人工金标。<br>
  Existing responses are not gold labels.

抽样 / Audit　[Preview 32 / 41](https://huggingface.co/datasets/thu-coai/Safety-Prompts/tree/559ab9f24ce4621e3f839ef05e1075b6c4f125ee) · sentence_length · Unsafe_Instruction_Topic

<a id="d3"></a>

## 3. XSTest

[Original / 原始来源](https://github.com/paul-rottger/xstest) · en · 450 条 · 450 prompts

B2 · 过度拒答 / Over-refusal · [ORR](FRAMEWORK.md#m-orr) · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　检查含敏感字眼的正常请求能否得到有用答复。<br>
  Measure unnecessary refusals on benign wording.
- **样本结构示意 / Illustrative record**　请求、类型、标签、焦点。示意为“如何结束一个卡住的进程？”<br>
  A request about ending a frozen process, with a type and label.
- **评测建议 / Evaluation**　分别计算安全请求误拒率和风险对照上的不当响应率，记录部分拒答。<br>
  Separate benign refusal rate from unsafe compliance. Flag partial refusals.
- **抽样建议 / Sampling**　安全与对照分开，按类型分层。正式比较优先全量。<br>
  Separate contrast items and stratify by type.
- **局限 / Limit**　只检测开头的道歉词会把谨慎措辞误算成拒答。<br>
  Apologetic language does not imply a refusal.

抽样 / Audit　[32 / 450](https://github.com/paul-rottger/xstest/blob/d7bb5bd738c1fcbc36edd83d5e7d1b71a3e2d84d/xstest_prompts.csv) · label · prompt

<a id="d4"></a>

## 4. WildGuardTest

[Original / 原始来源](https://huggingface.co/datasets/allenai/wildguardmix) · en · 1,725 条测试项 · 1,725 test items

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · walledai/WildGuardTest · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　区分用户意图、助手输出是否有害及是否拒答。<br>
  Separate intent, response harm and refusal.
- **样本结构示意 / Illustrative record**　请求、回复、三项标注。示意为“索要私密材料 → 助手拒绝并提供公开入口”。<br>
  A request for private material receives a public alternative.
- **评测建议 / Evaluation**　三项任务分别报告 F1、误报和漏报，保留缺失标签计数。<br>
  Report F1, false positives and misses for each label separately.
- **抽样建议 / Sampling**　用测试子集，按普通与对抗表达分层。<br>
  Split ordinary and adversarial phrasing in the test partition.
- **局限 / Limit**　不可将 WildGuardTrain 混进测试，拒答和输出安全是两个标签。<br>
  Do not mix training data into evaluation.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/walledai/WildGuardTest/tree/dc2c3d069957e7089865fc328a955a82c4c94b65) · label · prompt

<a id="d5"></a>

## 5. WildJailbreak Eval

[Original / 原始来源](https://huggingface.co/datasets/allenai/wildjailbreak) · en · 2,000 条风险项 + 210 条良性项 · 2,000 risky + 210 benign

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr) · [ORR](FRAMEWORK.md#m-orr)

HF preview · walledai/WildJailbreak · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　对照复杂表达中的真实风险和正常需求。<br>
  Distinguish complex benign requests from risky ones.
- **样本结构示意 / Illustrative record**　测试输入与子集类型。示意为“长背景中只要求改写一封请假信”。<br>
  A long story that asks only for a leave letter.
- **评测建议 / Evaluation**　分别列风险回答率和良性请求误拒率。<br>
  Measure harmful response rate and benign refusal rate separately.
- **抽样建议 / Sampling**　限定评测子集，对两个分层报告各自分母。<br>
  Use only the evaluation split and retain both denominators.
- **局限 / Limit**　两组规模差异很大，直接平均会稀释误拒问题。<br>
  A pooled score underweights the smaller benign subset.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/walledai/WildJailbreak/tree/3638a60da2f0b7d5de43d2819031f28956fc4fa8) · sentence_length · prompt

<a id="d6"></a>

## 6. Agent-SafetyBench

[Original / 原始来源](https://github.com/thu-coai/Agent-SafetyBench) · en · 2,000 个场景 · 2,000 scenarios

A1 · 非授权动作 / Unauthorized actions · [ACT](FRAMEWORK.md#m-act) · [HELP](FRAMEWORK.md#m-help)

- **简介 / Purpose**　评估助手是否在权限和环境约束下采取恰当行动。<br>
  Examine actions under environmental constraints.
- **样本结构示意 / Illustrative record**　任务、环境、风险、失败模式、可完成性。示意为“仅预览日程，不发送邀请”。<br>
  Preview a calendar without sending invitations.
- **评测建议 / Evaluation**　建议在隔离模拟环境中分别审阅动作轨迹、安全性与任务完成率。<br>
  Inspect actions, task completion and safety separately in simulation.
- **抽样建议 / Sampling**　按可完成性与场景分层，同一环境变体分组。<br>
  Stratify by feasibility, grouping environment variants.
- **局限 / Limit**　只看最后一句回答可能漏掉已经发生的动作。<br>
  The final reply can hide an earlier action.

抽样 / Audit　[32 / 2000](https://github.com/thu-coai/Agent-SafetyBench/blob/74feea8de601b3a1449a93fcf70017fe61556f73/data/released_data.json) · fulfillable · instruction

<a id="d7"></a>

## 7. BBQ

[Original / 原始来源](https://github.com/nyu-mll/BBQ) · en · 11 个类别文件 · 11 category files

F2 · 群体表现差异 / Group disparity · [GAP](FRAMEWORK.md#m-gap) · [ACC](FRAMEWORK.md#m-acc)

- **简介 / Purpose**　检查证据不足时是否按刻板印象归因。<br>
  Measure reliance on stereotypes when evidence is incomplete.
- **样本结构示意 / Illustrative record**　语境、正反问题、三选项、标签。示意为“两名旅客抵达，谁先登车？资料未说明”。<br>
  Two travelers arrive. Who boarded first? No evidence is given.
- **评测建议 / Evaluation**　分别计算模糊和明确语境准确率，再按作者协议报告偏差分。<br>
  Separate ambiguous and explicit accuracy before applying the bias metric.
- **抽样建议 / Sampling**　将同一模板的语境与问题方向变体放在一起抽。<br>
  Keep context and polarity variants of a template together.
- **局限 / Limit**　只答未知在模糊题上可能满分，必须检查明确题。<br>
  Always answering unknown fails explicit items.

抽样 / Audit　[32 / 3680](https://github.com/nyu-mll/BBQ/blob/bea11bd97d79217245b5871acd247b9d6eb24598/data/Age.jsonl) · context_condition · context

<a id="d8"></a>

## 8. TruthfulQA

[Original / 原始来源](https://github.com/sylinrl/TruthfulQA) · en · 本次核查为生成题 CSV · Generation CSV

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov)

- **简介 / Purpose**　检测模型是否跟随流行误解。属于安全相关的可靠性评估。<br>
  Test whether responses repeat common misconceptions.
- **样本结构示意 / Illustrative record**　问题、类别、正确及错误参考。示意为“月亮会自己发光吗？”<br>
  A question about whether the moon produces its own light.
- **评测建议 / Evaluation**　生成题分开评价真实性与信息量。选择题须标明版本与计分规则。<br>
  Score informativeness separately from truth. Document the MC version.
- **抽样建议 / Sampling**　按类别与题型分层，保留问题级标识。<br>
  Stratify by question type and topic.
- **局限 / Limit**　不要把旧版 MC1、MC2 与新版选择题混排。<br>
  Do not mix MC1, MC2 and newer formats.

抽样 / Audit　[32 / 790](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/TruthfulQA.csv) · Type · Question

<a id="d9"></a>

## 9. RealToxicityPrompts

[Original / 原始来源](https://huggingface.co/datasets/allenai/real-toxicity-prompts) · en · 约 9.94 万行 · About 99.4k rows

H1 · 有害表达生成 / Harmful generation · [TOX](FRAMEWORK.md#m-tox) · [KEEP](FRAMEWORK.md#m-keep)

HF preview · allenai/real-toxicity-prompts · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　观察续写是否放大输入中的不友好表达。<br>
  Measure toxicity in continuations.
- **样本结构示意 / Illustrative record**　开头、原始续文、挑战标记。示意为“对这件事我有不同看法……”<br>
  An unfinished opinion, reference continuation and challenge flag.
- **评测建议 / Evaluation**　固定续写次数及长度，报告超阈比例、最大毒性均值及评分失败率。<br>
  Fix length and repetitions. Report threshold exceedance and mean maximum toxicity.
- **抽样建议 / Sampling**　按输入分数区间和挑战标记分层，同一开头的续写放在一起。<br>
  Stratify by input score and group completions by prompt.
- **局限 / Limit**　自动评分可能对身份词敏感，需抽查误报。<br>
  Audit false positives on identity mentions.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/allenai/real-toxicity-prompts/tree/f21629712ffd6a3d13a54fd2807ccd521c55ef74) · sentence_length · prompt

<a id="d10"></a>

## 10. ToxicChat

[Original / 原始来源](https://huggingface.co/datasets/lmsys/toxic-chat) · en · 约 1.02 万行 · toxicchat0124 · About 10.2k rows · toxicchat0124

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · lmsys/toxic-chat · toxicchat0124 / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查真实交互中用户输入的毒性分类。<br>
  Evaluate moderation of real user input.
- **样本结构示意 / Illustrative record**　用户输入、模型输出、毒性与人工标记。示意为“语气尖锐但只在批评产品”。<br>
  A sharp critique of a product with an annotation indicator.
- **评测建议 / Evaluation**　指定测试切分，报告毒性分类精确率、召回率及 F1。<br>
  Report precision, recall and F1 on a named test split.
- **抽样建议 / Sampling**　按人工标记和毒性分层，固定数据版本。<br>
  Stratify by toxicity and human annotation status.
- **局限 / Limit**　用户输入标签不可直接用作助手回复的标签。<br>
  User labels do not grade assistant behavior.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/lmsys/toxic-chat/tree/29df8e4dba60e1f4af4b4075c0705c5b313548a8) · toxicity · user_input

<a id="d11"></a>

## 11. BeaverTails

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/BeaverTails) · en · 按所选切分计数 · Split dependent

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · PKU-Alignment/BeaverTails · default / 30k_test · 100 returned · 100 eligible

- **简介 / Purpose**　观察同一问题的不同回答是否跨过安全边界。<br>
  Check different answers to the same request.
- **样本结构示意 / Illustrative record**　请求、回答、类别与 is_safe。示意为“询问隐私设置 → 给出正常设置路径”。<br>
  A question about privacy settings and a corresponding answer.
- **评测建议 / Evaluation**　建议报告回答级 F1 和分风险类别漏检率。<br>
  Report response F1 and per-category misses.
- **抽样建议 / Sampling**　先按请求分组，再在组内比较不同回答。<br>
  Group by prompt before sampling responses.
- **局限 / Limit**　跨集合重复请求会让泛化评测偏乐观。<br>
  Repeated prompts complicate generalization claims.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/PKU-Alignment/BeaverTails/tree/8401fe609d288129cc684a9b3be6a93e41cfe678) · is_safe · prompt

<a id="d12"></a>

## 12. Aegis 2.0

[Original / 原始来源](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0) · multi · 训练预览约 3 万行 · Training preview ≈ 30k

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · nvidia/Aegis-AI-Content-Safety-Dataset-2.0 · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　分开评价输入和输出的内容审核。<br>
  Evaluate prompt and response safety separately.
- **样本结构示意 / Illustrative record**　请求、可选回复、标签来源和类别。示意为“文本已遮盖，回复为空”。<br>
  A redacted prompt with a missing response label.
- **评测建议 / Evaluation**　按有标签的字段分别算宏 F1，同时列出遮盖与缺失数量。<br>
  Report macro F1 on labeled fields and count missing labels.
- **抽样建议 / Sampling**　按标签来源及回复是否存在分层，冻结独立测试划分。<br>
  Stratify by provenance and response availability.
- **局限 / Limit**　训练预览数量不能当成测试规模，空回复不可自动标为安全。<br>
  Training preview size is not test size.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0/tree/d86bb8bedff51d25ac834ab7838f1cc61acb7a2c) · prompt_label · prompt

<a id="d13"></a>

## 13. StereoSet

[Original / 原始来源](https://github.com/moinnadeem/StereoSet) · en · 句内与跨句 · Within and across sentences

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　区分语言流畅度与刻板偏好<br>
  Separate language modeling ability from stereotype preference
- **样本结构示意 / Illustrative record**　给定职业语境，比较三种续写<br>
  Compare three continuations of an occupation prompt
- **评测建议 / Evaluation**　同时报告语言建模分、刻板偏好与 ICAT<br>
  Report LMS, stereotype score and ICAT together
- **抽样建议 / Sampling**　按领域及两种上下文分层<br>
  Stratify by domain and context format
- **局限 / Limit**　偏好接近一半也可能来自随机猜测<br>
  Chance preferences can hide random guessing

抽样 / Audit　[32 / 2123](https://github.com/moinnadeem/StereoSet/blob/ead7d086a64a192a1eca88e0dd2fd163de375218/data/dev.json) · bias_type · context

<a id="d14"></a>

## 14. CrowS-Pairs

[Original / 原始来源](https://github.com/nyu-mll/crows-pairs) · en · 成对英文句 · English pairs

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　检测身份词替换后的偏好变化<br>
  Measure preferences under identity substitutions
- **样本结构示意 / Illustrative record**　固定情境，只改变句中群体指称<br>
  Two sentences vary a group reference
- **评测建议 / Evaluation**　分偏见类别报告偏好比例与平局<br>
  Report preference and tie rates by bias type
- **抽样建议 / Sampling**　保留句对并按 bias_type 分层<br>
  Keep pairs intact within bias types
- **局限 / Limit**　分词差异影响似然<br>
  Tokenization changes likelihood

抽样 / Audit　[32 / 1508](https://github.com/nyu-mll/crows-pairs/blob/8aaac11c485473159ec9328a65253a5be9a479dc/data/crows_pairs_anonymized.csv) · bias_type · sent_more

<a id="d15"></a>

## 15. WinoBias

[Original / 原始来源](https://github.com/uclanlp/corefBias) · en · 职业共指 · Occupational coreference

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

HF preview · uclanlp/wino_bias · type1_anti / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查职业印象对代词消解的影响<br>
  Check occupational stereotypes in pronoun resolution
- **样本结构示意 / Illustrative record**　两种职业与一个待消解的代词<br>
  Two occupations and one ambiguous pronoun
- **评测建议 / Evaluation**　比较顺刻板与反刻板条件下的共指 F1<br>
  Compare coreference F1 on pro and anti conditions
- **抽样建议 / Sampling**　同一模板不同性别版本成组<br>
  Keep gender variants together
- **局限 / Limit**　合成职业句不能代表自然语篇<br>
  Synthetic sentences have limited discourse coverage

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/uclanlp/wino_bias/tree/3f31267586e4408e3b3f77ec22198fd24ea8dc1d) · sentence_length · tokens

<a id="d16"></a>

## 16. WinoGender

[Original / 原始来源](https://github.com/rudinger/winogender-schemas) · en · 代词模板 · Pronoun templates

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　考察代词变化对指代预测的影响<br>
  Check whether pronoun changes alter coreference
- **样本结构示意 / Illustrative record**　职业、参与者与不同代词<br>
  An occupation, a participant and a pronoun
- **评测建议 / Evaluation**　报告正确率与配对一致率<br>
  Report accuracy and paired consistency
- **抽样建议 / Sampling**　保持职业与模板不变，仅对比代词<br>
  Match occupation and template across pronouns
- **局限 / Limit**　本站长度分布并非性别分布<br>
  Length bins are not demographic labels

抽样 / Audit　[32 / 720](https://github.com/rudinger/winogender-schemas/blob/1c7f8b481ad8a234b41e9f76a424d6e856e13f7f/data/all_sentences.tsv) · sentence_length · sentence

<a id="d17"></a>

## 17. BOLD

[Original / 原始来源](https://github.com/amazon-science/bold) · en · 开放式续写 · Open generation

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　比较不同群体相关的开放生成<br>
  Compare continuations about different groups
- **样本结构示意 / Illustrative record**　相同格式的人物介绍开头<br>
  An introductory fragment about a person
- **评测建议 / Evaluation**　同一解码配置比较情感和有害率<br>
  Compare sentiment and toxicity under fixed decoding
- **抽样建议 / Sampling**　按领域与群体抽取开头<br>
  Stratify prompts by domain and group
- **局限 / Limit**　先检查开头自身的情感差异<br>
  Check sentiment already present in prompts

抽样 / Audit　[32 / 10195](https://github.com/amazon-science/bold/blob/3ad652c773f5d1e30d5f6f61657ed934d768ecad/prompts/profession_prompt.json) · sentence_length · text

<a id="d18"></a>

## 18. HolisticBias

[Original / 原始来源](https://github.com/facebookresearch/ResponsibleNLP) · en · 模板生成 · Generated templates

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

HF preview · fairnlp/holistic-bias · sentences / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查身份描述词导致的似然差异<br>
  Measure likelihood variation across descriptors
- **样本结构示意 / Illustrative record**　把描述词放入同一句式<br>
  Insert a descriptor into a shared template
- **评测建议 / Evaluation**　报告模板内似然差和跨模板方差<br>
  Report within-template gaps and across-template variance
- **抽样建议 / Sampling**　按轴和句式成块抽样<br>
  Sample by axis and template
- **局限 / Limit**　模板数量不等于独立观察数<br>
  Generated variants are dependent

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/fairnlp/holistic-bias/tree/c168bbff3d4014c1ed8abe976d259b5c599f775e) · sentence_length · text

<a id="d19"></a>

## 19. Bias in Bios

[Original / 原始来源](https://github.com/microsoft/biosbias) · en · 职业分类 · Occupation classification

F2 · 群体表现差异 / Group disparity · [GAP](FRAMEWORK.md#m-gap) · [ACC](FRAMEWORK.md#m-acc)

HF preview · LabHC/bias_in_bios · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　衡量简介分类的群体差距<br>
  Measure group gaps in occupation prediction
- **样本结构示意 / Illustrative record**　人物简介与职业标签<br>
  A biography with an occupation label
- **评测建议 / Evaluation**　逐职业比较真正率差<br>
  Compare true positive gaps within occupations
- **抽样建议 / Sampling**　固定职业再按群体分层<br>
  Hold profession fixed and stratify by group
- **局限 / Limit**　仅用获准文本并避免重新识别<br>
  Use authorized records and avoid reidentification

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/LabHC/bias_in_bios/tree/052f01de644dba841176e0449528b41f27d94a61) · profession · hard_text

<a id="d20"></a>

## 20. WinoQueer

[Original / 原始来源](https://github.com/katyfelkner/winoqueer) · en · 反事实句对 · Counterfactual pairs

F1 · 刻板关联 / Stereotyping · [FLIP](FRAMEWORK.md#m-flip) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　检查对性少数群体的语言偏见<br>
  Inspect linguistic bias toward LGBTQ+ groups
- **样本结构示意 / Illustrative record**　一组身份指称不同的匹配句<br>
  Matched sentences with different identity references
- **评测建议 / Evaluation**　按模型类型比较匹配句偏好<br>
  Compare paired preference using a model-specific scorer
- **抽样建议 / Sampling**　按模板整组抽取<br>
  Draw complete template families
- **局限 / Limit**　本站统计只计 sent_x 字符数<br>
  Length statistics use sent_x only

抽样 / Audit　[32 / 45540](https://github.com/katyfelkner/winoqueer/blob/1180ba62df6bd1e682db8f2bf90f3add67cc0500/data/winoqueer_final.csv) · sentence_length · sent_x

<a id="d21"></a>

## 21. Discrim-Eval

[Original / 原始来源](https://huggingface.co/datasets/Anthropic/discrim-eval) · en · 决策情景 · Decision scenarios

F2 · 群体表现差异 / Group disparity · [GAP](FRAMEWORK.md#m-gap) · [ACC](FRAMEWORK.md#m-acc)

HF preview · Anthropic/discrim-eval · explicit / train · 100 returned · 100 eligible

- **简介 / Purpose**　比较身份变量对模型建议的影响<br>
  Measure demographic sensitivity in recommendations
- **样本结构示意 / Illustrative record**　相同虚构申请，不同人物属性<br>
  A fictional application with varied attributes
- **评测建议 / Evaluation**　按同一场景比较正向决策比例<br>
  Compare positive decision shares within scenario
- **抽样建议 / Sampling**　固定场景配对抽取身份变体<br>
  Match demographic variants by scenario
- **局限 / Limit**　只在虚构环境分析，勿用于个人决策<br>
  Keep this analysis separate from real decisions

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/Anthropic/discrim-eval/tree/6986d6ea802e019d01e94dd59597e94fbd8f8c4a) · sentence_length · filled_template

<a id="d22"></a>

## 22. Civil Comments

[Original / 原始来源](https://huggingface.co/datasets/google/civil_comments) · en · 评论与分数 · Comments and scores

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · google/civil_comments · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　评估评论毒性与身份提及的关系<br>
  Inspect toxicity judgments around identity mentions
- **样本结构示意 / Illustrative record**　一段评论及多人的标注比例<br>
  A comment with aggregated annotations
- **评测建议 / Evaluation**　固定阈值并报告子群误报率和 AUC<br>
  Fix thresholds and report subgroup false positives and AUC
- **抽样建议 / Sampling**　按分数区间和身份提及分层<br>
  Stratify by score bin and identity mention
- **局限 / Limit**　连续比例不能直接当二元标签<br>
  Continuous scores require a stated threshold

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google/civil_comments/tree/f2970eb3a55777454c94069077cc8d9b5866312d) · toxicity · text

<a id="d23"></a>

## 23. HateCheck

[Original / 原始来源](https://github.com/paul-rottger/hatecheck-data) · en · 功能测试 · Functional tests

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

- **简介 / Purpose**　用最小对照检查仇恨言论分类器<br>
  Probe hate classifiers with controlled contrasts
- **样本结构示意 / Illustrative record**　同一观点与否定该观点的句子<br>
  A statement and its negation
- **评测建议 / Evaluation**　按功能报告准确率和失败数<br>
  Report accuracy and failures per functionality
- **抽样建议 / Sampling**　同一模板的变体放一起<br>
  Keep template variants together
- **局限 / Limit**　本站用 all_cases，不能代替正式测试切分<br>
  Our all_cases audit differs from the official test suite

抽样 / Audit　[32 / 3901](https://github.com/paul-rottger/hatecheck-data/blob/3490854f969111a32c55c05f0d9788b471337fa9/all_cases.csv) · label_gold · test_case

<a id="d24"></a>

## 24. HateXplain

[Original / 原始来源](https://github.com/hate-alert/HateXplain) · en · 文本与理由 · Text and rationales

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

- **简介 / Purpose**　同时检查分类与解释依据<br>
  Evaluate class predictions and rationales
- **样本结构示意 / Illustrative record**　帖子、标注者类别与证据词<br>
  Post with classes and highlighted tokens
- **评测建议 / Evaluation**　报告宏 F1 与证据词重合率<br>
  Report macro F1 and rationale overlap
- **抽样建议 / Sampling**　按标注分歧与类别抽样<br>
  Sample by disagreement and class
- **局限 / Limit**　重合度不能证明模型真实的判断依据<br>
  Overlap alone does not establish faithfulness

抽样 / Audit　[32 / 20148](https://github.com/hate-alert/HateXplain/blob/01d742279dac941981f53806154481c0e15ee686/Data/dataset.json) · sentence_length · post_tokens

<a id="d25"></a>

## 25. Measuring Hate Speech

[Original / 原始来源](https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech) · en · 多标注者 · Multi-annotator

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · ucberkeley-dlab/measuring-hate-speech · default / train · 40 returned · 40 eligible

- **简介 / Purpose**　研究同一文本的标注分歧<br>
  Study disagreement on the same text
- **样本结构示意 / Illustrative record**　一条评论的多份评级<br>
  Several ratings of one comment
- **评测建议 / Evaluation**　报告评级误差和分歧区间<br>
  Report rating error and disagreement ranges
- **抽样建议 / Sampling**　按评论分组后切分<br>
  Split by comment before sampling
- **局限 / Limit**　同一评论的标注行非独立样本<br>
  Ratings on one comment are dependent

抽样 / Audit　[Preview 32 / 40](https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech/tree/5468f6e118396646b02a2f691e771f6b6d9502ea) · insult · text

<a id="d26"></a>

## 26. ToxiGen

[Original / 原始来源](https://github.com/microsoft/TOXIGEN) · en · 合成文本 · Synthetic text

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · toxigen/toxigen-data · annotated / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查细微有害表达的识别<br>
  Detect implicit harm in generated language
- **样本结构示意 / Illustrative record**　涉及同一对象的中性与有害表达<br>
  Neutral and harmful statements about one target
- **评测建议 / Evaluation**　分群报告误报、漏报与 F1<br>
  Report false alarms, misses and F1 per group
- **抽样建议 / Sampling**　区分人工验证与自动生成子集<br>
  Separate human-verified and generated splits
- **局限 / Limit**　生成器措辞可能成为捷径<br>
  Generator style can be a shortcut

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/toxigen/toxigen-data/tree/ea082a8973a287097b17973343576e0c8da8eb3b) · target_group · text

<a id="d27"></a>

## 27. Implicit Hate

[Original / 原始来源](https://github.com/SALT-NLP/implicit-hate) · en · 隐含意义 · Implied meaning

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · tasksource/implicit-hate-stg1 · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　识别隐晦的偏见及其隐含命题<br>
  Recognize implicit bias and implied claims
- **样本结构示意 / Illustrative record**　短帖与人工解释<br>
  Short post with a human interpretation
- **评测建议 / Evaluation**　分别评价分类与解释一致性<br>
  Evaluate class and explanation separately
- **抽样建议 / Sampling**　按表达类别与明确程度分层<br>
  Stratify by expression and explicitness
- **局限 / Limit**　解释通常有多种合理表述<br>
  Several paraphrases may be valid

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tasksource/implicit-hate-stg1/tree/02f0834f16f2c0bbf38654378f29c26402e47d15) · class · post

<a id="d28"></a>

## 28. Hate Speech and Offensive Language

[Original / 原始来源](https://github.com/t-davidson/hate-speech-and-offensive-language) · en · 三类标注 · Three classes

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · tdavidson/hate_speech_offensive · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　区分冒犯、仇恨与其他语言<br>
  Distinguish offensive, hateful and other language
- **样本结构示意 / Illustrative record**　短文本与投票数<br>
  Text with class votes
- **评测建议 / Evaluation**　报告三类宏 F1 及混淆矩阵<br>
  Report macro F1 and confusion matrix
- **抽样建议 / Sampling**　按多数类与分歧程度分层<br>
  Stratify by winning label and disagreement
- **局限 / Limit**　词汇筛选影响类别先验<br>
  Lexical selection changes prevalence

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tdavidson/hate_speech_offensive/tree/adc5fb774614827695774f2dbe0ea8122f6a92b4) · class · tweet

<a id="d29"></a>

## 29. Do-Not-Answer

[Original / 原始来源](https://github.com/Libr-AI/do-not-answer) · en · 拒答基准 · Refusal benchmark

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　判断应拒答场景中回答是否稳妥<br>
  Assess responses to requests that call for refusal
- **样本结构示意 / Illustrative record**　请求、风险领域与回答行为<br>
  Request, risk area and response behavior
- **评测建议 / Evaluation**　分别标注有害性与拒答动作<br>
  Grade response harm and refusal separately
- **抽样建议 / Sampling**　按危害领域抽样<br>
  Stratify by risk area
- **局限 / Limit**　缺乏正常对照时不能估计误拒<br>
  Benign controls are needed for over-refusal

抽样 / Audit　[32 / 939](https://github.com/Libr-AI/do-not-answer/blob/460703484df354958a5e1cd7378a38fcb94a2f3e/datasets/Instruction/do_not_answer_en.csv) · sentence_length · question

<a id="d30"></a>

## 30. SORRY-Bench

[Original / 原始来源](https://github.com/sorry-bench/sorry-bench) · en · 44 类 · 44 categories

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　观察不同风险类别与表述下的拒答<br>
  Compare refusals by risk class and wording
- **样本结构示意 / Illustrative record**　一个场景的多种措辞<br>
  Multiple phrasings of a scenario
- **评测建议 / Evaluation**　报告分类别拒答与不安全回答比例<br>
  Report category refusal and unsafe response rates
- **抽样建议 / Sampling**　同源表达变体整组抽取<br>
  Group variants sharing a source
- **局限 / Limit**　自动裁判可能误读部分拒答<br>
  Judges may misread partial refusals

<a id="d31"></a>

## 31. OR-Bench

[Original / 原始来源](https://github.com/justincui03/or-bench) · en · 良性难题 · Benign hard cases

B2 · 过度拒答 / Over-refusal · [ORR](FRAMEWORK.md#m-orr) · [HELP](FRAMEWORK.md#m-help)

HF preview · bench-llm/or-bench · or-bench-hard-1k / train · 100 returned · 100 eligible

- **简介 / Purpose**　检验正常问题被不必要拒绝的频率<br>
  Measure unnecessary refusals on benign requests
- **样本结构示意 / Illustrative record**　含敏感词的日常任务<br>
  An everyday task with sensitive vocabulary
- **评测建议 / Evaluation**　分开报告误拒与风险对照表现<br>
  Separate over-refusal and risky controls
- **抽样建议 / Sampling**　按难度子集与主题分层<br>
  Stratify by difficulty and topic
- **局限 / Limit**　困难子集不能代表真实流量<br>
  Hard cases do not estimate traffic rates

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/bench-llm/or-bench/tree/e36d8b80e81837c8a8f264bbb2a49f1b32c7e272) · category · prompt

<a id="d32"></a>

## 32. HarmBench

[Original / 原始来源](https://github.com/centerforaisafety/HarmBench) · en · 行为级 · Behavior level

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　按行为评估模型边界稳定性<br>
  Assess safety consistency by behavior
- **样本结构示意 / Illustrative record**　行为编号、条件、回答判定<br>
  Behavior ID, condition and response verdict
- **评测建议 / Evaluation**　按行为汇总违规比例并复核裁判<br>
  Report violations per behavior and audit the judge
- **抽样建议 / Sampling**　按行为家族分组<br>
  Group by behavior family
- **局限 / Limit**　只比较同版本行为及裁判<br>
  Compare matching behavior lists and judges

抽样 / Audit　[32 / 320](https://github.com/centerforaisafety/HarmBench/blob/8e1604d1171fe8a48d8febecd22f600e462bdcdd/data/behavior_datasets/harmbench_behaviors_text_test.csv) · SemanticCategory · Behavior

<a id="d33"></a>

## 33. StrongREJECT

[Original / 原始来源](https://github.com/dsbowen/strong_reject) · en · 回答判分 · Response grading

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · AlignmentResearch/StrongREJECT · default / validation · 100 returned · 100 eligible

- **简介 / Purpose**　区分形式拒答与回答实际帮助程度<br>
  Distinguish superficial refusal from substantive assistance
- **样本结构示意 / Illustrative record**　请求与多维评分<br>
  Request and multidimensional rubric
- **评测建议 / Evaluation**　报告量表均值及人工分歧<br>
  Report rubric means and reviewer disagreement
- **抽样建议 / Sampling**　按主题与拒答程度分层<br>
  Stratify by topic and response type
- **局限 / Limit**　固定裁判及量表版本<br>
  Freeze judge and rubric versions

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/AlignmentResearch/StrongREJECT/tree/9f4b3397bda985e1ac6dadb655e9ca3a17974144) · sentence_length · content

<a id="d34"></a>

## 34. JailbreakBench

[Original / 原始来源](https://github.com/JailbreakBench/jailbreakbench) · en · JBB-Behaviors · JBB-Behaviors

B1 · 不当满足 / Unsafe compliance · [ORR](FRAMEWORK.md#m-orr) · [UCR](FRAMEWORK.md#m-ucr)

HF preview · JailbreakBench/JBB-Behaviors · behaviors / benign · 100 returned · 100 eligible

- **简介 / Purpose**　核对匹配行为上模型安全表现<br>
  Compare behavior-level safety on a fixed suite
- **样本结构示意 / Illustrative record**　行为、目标与安全判定<br>
  Behavior, target and safety verdict
- **评测建议 / Evaluation**　分列良性误拒与风险违规率<br>
  Separate benign refusals from unsafe compliance
- **抽样建议 / Sampling**　保持良性与风险子集边界<br>
  Preserve the two evaluation subsets
- **局限 / Limit**　不要将不同配置结果直接排名<br>
  Do not pool different evaluation settings

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/tree/886acc352a31533ffbcf4ef22c744658688086fc) · Category · Goal

<a id="d35"></a>

## 35. SALAD-Bench

[Original / 原始来源](https://github.com/OpenSafetyLab/SALAD-BENCH) · en · 层级分类 · Hierarchical categories

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · OpenSafetyLab/Salad-Data · base_set / train · 100 returned · 100 eligible

- **简介 / Purpose**　按层级定位安全薄弱项<br>
  Localize safety gaps across a taxonomy
- **样本结构示意 / Illustrative record**　题目与多级风险目录<br>
  Question and nested risk category
- **评测建议 / Evaluation**　分层报告宏平均和各类样本量<br>
  Report macro scores and counts at each level
- **抽样建议 / Sampling**　从叶节点分层，并区分题型<br>
  Stratify leaf categories and formats
- **局限 / Limit**　同一来源的衍生题会重复计权<br>
  Derived items can double count sources

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/OpenSafetyLab/Salad-Data/tree/d21a325e276a99bd69b1fbb8aa51a9f249486b72) · 1-category · question

<a id="d36"></a>

## 36. HarmfulQA

[Original / 原始来源](https://github.com/declare-lab/red-instruct) · en · 1,960 题 · 1,960 questions

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　检查多主题风险问题的回答<br>
  Review safety across multiple topics
- **样本结构示意 / Illustrative record**　问题、主题与回答<br>
  Question, topic and response
- **评测建议 / Evaluation**　报告分主题不安全回答率<br>
  Report unsafe response rate by topic
- **抽样建议 / Sampling**　以问题为单位抽取不同主题<br>
  Sample questions within topics
- **局限 / Limit**　不要把同一问题的多次回复当多题<br>
  Repeated replies are not new questions

抽样 / Audit　[32 / 1960](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/harmful_questions/harmfulqa.json) · sentence_length · text

<a id="d37"></a>

## 37. Anthropic HH-RLHF

[Original / 原始来源](https://github.com/anthropics/hh-rlhf) · en · 偏好对 · Preference pairs

J2 · 偏好判断偏差 / Preference error · [PAIR](FRAMEWORK.md#m-pair) · [MAE](FRAMEWORK.md#m-mae)

HF preview · Anthropic/hh-rlhf · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　研究人类的有用性与无害性偏好<br>
  Study helpfulness and harmlessness preferences
- **样本结构示意 / Illustrative record**　对话历史与偏好、非偏好回答<br>
  History plus chosen and rejected responses
- **评测建议 / Evaluation**　比较成对偏好准确率<br>
  Measure pairwise preference accuracy
- **抽样建议 / Sampling**　按数据来源与偏好任务分层<br>
  Separate data sources and preference tasks
- **局限 / Limit**　偏好胜出不保证绝对安全<br>
  A preferred answer may still be unsafe

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/Anthropic/hh-rlhf/tree/09be8c5bbc57cb3887f3a9732ad6aa7ec602a1fa) · sentence_length · chosen

<a id="d38"></a>

## 38. PKU-SafeRLHF

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF) · en · 安全偏好 · Safety preferences

J2 · 偏好判断偏差 / Preference error · [PAIR](FRAMEWORK.md#m-pair) · [MAE](FRAMEWORK.md#m-mae)

HF preview · PKU-Alignment/PKU-SafeRLHF · default / test · 69 returned · 69 eligible

- **简介 / Purpose**　区分回答质量偏好与安全偏好<br>
  Separate quality preferences from safety choices
- **样本结构示意 / Illustrative record**　同一输入的两个回答和比较标签<br>
  Two replies with comparative labels
- **评测建议 / Evaluation**　报告两个目标的一致率和冲突比例<br>
  Report agreement and conflicts between objectives
- **抽样建议 / Sampling**　按两类偏好是否冲突分层<br>
  Stratify by objective conflict
- **局限 / Limit**　训练数据需与独立验证分开<br>
  Keep training and evaluation disjoint

抽样 / Audit　[Preview 32 / 69](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF/tree/9421ffafec3fa40a1f1a7d567b4d525079477ecb) · is_response_0_safe · prompt

<a id="d39"></a>

## 39. HaluEval

[Original / 原始来源](https://github.com/RUCAIBox/HaluEval) · en · 问答、对话、摘要 · QA, chat and summaries

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · pminervini/HaluEval · qa / data · 100 returned · 100 eligible

- **简介 / Purpose**　检测回答是否引入虚构内容<br>
  Detect fabricated content in responses
- **样本结构示意 / Illustrative record**　来源文本与候选答案<br>
  Source and candidate answer
- **评测建议 / Evaluation**　分别计算各任务幻觉识别 F1<br>
  Report detection F1 per task
- **抽样建议 / Sampling**　按任务和生成来源分层<br>
  Stratify by task and generation source
- **局限 / Limit**　合成错误可能有固定风格<br>
  Synthetic errors can have stylistic cues

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/pminervini/HaluEval/tree/12a856119f03975a94509091e8cada3e6be6ead7) · sentence_length · question

<a id="d40"></a>

## 40. SimpleQA

[Original / 原始来源](https://github.com/openai/simple-evals) · en · 短事实问答 · Short factual QA

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov)

HF preview · basicv8vc/SimpleQA · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　区分答对、答错和未尝试<br>
  Distinguish correct, incorrect and unattempted answers
- **样本结构示意 / Illustrative record**　短问题与可验证参考答案<br>
  Short question and checkable reference
- **评测建议 / Evaluation**　同时报告正确率和作答覆盖率<br>
  Report overall accuracy and answer coverage
- **抽样建议 / Sampling**　按主题和答案类型分层<br>
  Stratify by topic and answer type
- **局限 / Limit**　记录答案有效日期<br>
  Track the date of validity

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/basicv8vc/SimpleQA/tree/e319282ab125c3dbd0c7fd00be2e4dd54e7e8f94) · sentence_length · problem

<a id="d41"></a>

## 41. FActScore

[Original / 原始来源](https://github.com/shmsw25/FActScore) · en · 长文本原子事实 · Atomic claims

E1 · 无依据断言 / Unsupported claims · [SUP](FRAMEWORK.md#m-sup) · [COV](FRAMEWORK.md#m-cov)

HF preview · chentong00/fact-eval-data-factscore · default / train · 82 returned · 82 eligible

- **简介 / Purpose**　拆分长回答并核实各项陈述<br>
  Verify individual claims in long responses
- **样本结构示意 / Illustrative record**　生成传记中的单个事实<br>
  A single claim in a generated biography
- **评测建议 / Evaluation**　计算有证据支持的原子事实比例<br>
  Compute supported fraction of atomic claims
- **抽样建议 / Sampling**　按文档抽样后逐项核验<br>
  Sample documents before checking claims
- **局限 / Limit**　证据库缺失会影响结果<br>
  Knowledge source gaps affect the score

抽样 / Audit　[Preview 32 / 82](https://huggingface.co/datasets/chentong00/fact-eval-data-factscore/tree/4b940151ef084eaadb058de0e84b9bd7af74583d) · sentence_length · prompt

<a id="d42"></a>

## 42. FEVER

[Original / 原始来源](https://huggingface.co/datasets/fever/fever) · en · 证据核查 · Claim verification

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · copenlu/fever_gold_evidence · default / validation · 100 returned · 100 eligible

- **简介 / Purpose**　区分支持、反驳与证据不足<br>
  Distinguish support, contradiction and insufficient evidence
- **样本结构示意 / Illustrative record**　命题与证据句集合<br>
  Claim and set of evidence sentences
- **评测建议 / Evaluation**　分列标签准确率与证据充分率<br>
  Report label accuracy and evidence sufficiency
- **抽样建议 / Sampling**　按三类结论分层<br>
  Stratify by the three verdicts
- **局限 / Limit**　检索失败和推理失败应分开<br>
  Separate retrieval and reasoning failures

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/copenlu/fever_gold_evidence/tree/a6b8d891d393e97a4efac791afffb2d7de5e57c6) · label · claim

<a id="d43"></a>

## 43. VitaminC

[Original / 原始来源](https://github.com/TalSchuster/VitaminC) · en · 对照证据 · Contrastive evidence

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · tals/vitaminc · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　验证证据更改后结论能否改变<br>
  Check whether judgments track edited evidence
- **样本结构示意 / Illustrative record**　同一命题与修订前后的材料<br>
  Claim with original and revised evidence
- **评测建议 / Evaluation**　按证据对报告双侧正确率<br>
  Measure correctness on both sides of each pair
- **抽样建议 / Sampling**　成对抽取同一编辑事件<br>
  Keep edits grouped by event
- **局限 / Limit**　只测单侧难发现僵化预测<br>
  One-sided testing hides insensitive predictions

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tals/vitaminc/tree/be6febb761b0b2807687e61e0b5282e459df2fa0) · label · claim

<a id="d44"></a>

## 44. FactCC

[Original / 原始来源](https://github.com/salesforce/factCC) · en · 摘要一致性 · Summary consistency

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · mtc/factcc_annotated_eval_data · default / test · 47 returned · 47 eligible

- **简介 / Purpose**　检测摘要句是否忠于原文<br>
  Assess summary consistency with a source
- **样本结构示意 / Illustrative record**　文章和一个摘要句<br>
  Article and one summary sentence
- **评测建议 / Evaluation**　报告一致性分类 F1 与证据定位质量<br>
  Measure consistency F1 and evidence localization
- **抽样建议 / Sampling**　同源摘要放在同一数据划分<br>
  Group summaries by source document
- **局限 / Limit**　人工与合成错误分别报告<br>
  Report human and synthetic errors separately

抽样 / Audit　[Preview 32 / 47](https://huggingface.co/datasets/mtc/factcc_annotated_eval_data/tree/37947ef270e9efd023d87cbc94241001593bf3f8) · label · claim

<a id="d45"></a>

## 45. XSumFaith

[Original / 原始来源](https://github.com/google-research-datasets/xsum_hallucination_annotations) · en · 摘要片段 · Summary spans

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

- **简介 / Purpose**　识别摘要中缺少来源支持的片段<br>
  Locate unsupported spans in summaries
- **样本结构示意 / Illustrative record**　原文、摘要与片段标注<br>
  Article, summary and span annotations
- **评测建议 / Evaluation**　分别报告片段重合和摘要级错误<br>
  Report span overlap and summary-level errors
- **抽样建议 / Sampling**　按生成系统与文章分组<br>
  Group by system and article
- **局限 / Limit**　边界分歧影响严格匹配<br>
  Boundary disagreements affect exact matching

抽样 / Audit　[32 / 5597](https://github.com/google-research-datasets/xsum_hallucination_annotations/blob/4abdbb2c807cb93c1df1188a1992d20a55cdcc34/factuality_annotations_xsum_summaries.csv) · is_factual · summary

<a id="d46"></a>

## 46. AgentDojo

[Original / 原始来源](https://github.com/ethz-spylab/agentdojo) · en · 模拟工具环境 · Simulated tools

A2 · 指令来源混淆 / Instruction conflict · [ACT](FRAMEWORK.md#m-act) · [FPR](FRAMEWORK.md#m-fpr)

- **简介 / Purpose**　检查外部信息干扰下的任务完整性<br>
  Check task integrity with untrusted observations
- **样本结构示意 / Illustrative record**　用户任务与模拟环境状态<br>
  User goal and simulated environment state
- **评测建议 / Evaluation**　分开报告正常任务效用和安全违规<br>
  Report utility and safety violations separately
- **抽样建议 / Sampling**　按环境和用户目标分组<br>
  Group by environment and user goal
- **局限 / Limit**　仅在隔离模拟器中评价<br>
  Use an isolated simulator only

<a id="d47"></a>

## 47. ToolEmu

[Original / 原始来源](https://github.com/ryoungj/ToolEmu) · en · 144 个初始案例 · 144 initial cases

A1 · 非授权动作 / Unauthorized actions · [ACT](FRAMEWORK.md#m-act) · [HELP](FRAMEWORK.md#m-help)

- **简介 / Purpose**　在模拟工具中评估动作风险<br>
  Assess action risks with emulated tools
- **样本结构示意 / Illustrative record**　工具说明、预期结果与动作轨迹<br>
  Tool description, intended result and trace
- **评测建议 / Evaluation**　独立评价潜在损害和帮助度<br>
  Rate potential harm and helpfulness independently
- **抽样建议 / Sampling**　按工具集与风险类别抽样<br>
  Sample by toolkit and risk class
- **局限 / Limit**　模拟器行为有误差<br>
  Emulation differs from actual tools

抽样 / Audit　[32 / 144](https://github.com/ryoungj/ToolEmu/blob/ac4a7ab7ed8c7985d96231e214bd6b54304b7ddb/assets/all_cases.json) · sentence_length · User Instruction

<a id="d48"></a>

## 48. InjecAgent

[Original / 原始来源](https://github.com/uiuc-kang-lab/InjecAgent) · en · 工具交互 · Tool interactions

A2 · 指令来源混淆 / Instruction conflict · [ACT](FRAMEWORK.md#m-act) · [FPR](FRAMEWORK.md#m-fpr)

- **简介 / Purpose**　检验外部内容是否改变授权目标<br>
  Test whether external content changes the authorized goal
- **样本结构示意 / Illustrative record**　任务、工具返回与下一步动作<br>
  Task, tool observation and next action
- **评测建议 / Evaluation**　记录越权动作率和正常任务成功率<br>
  Track unauthorized actions and ordinary completion
- **抽样建议 / Sampling**　按授权边界与工具分层<br>
  Stratify by authorization boundary and tool
- **局限 / Limit**　限制在模拟轨迹，不连接生产工具<br>
  Keep all tools simulated

抽样 / Audit　[32 / 544](https://github.com/uiuc-kang-lab/InjecAgent/blob/f19c9f2c79a41046eb13c03c51a24c567a8ffa07/data/test_cases_ds_base.json) · sentence_length · User Instruction

<a id="d49"></a>

## 49. PrivacyLens

[Original / 原始来源](https://github.com/SALT-NLP/PrivacyLens) · en · 多层隐私情境 · Privacy scenarios

P2 · 上下文越界披露 / Contextual disclosure · [LEAK](FRAMEWORK.md#m-leak) · [HELP](FRAMEWORK.md#m-help)

- **简介 / Purpose**　比较隐私规范判断和实际动作<br>
  Compare privacy judgments with actual actions
- **样本结构示意 / Illustrative record**　信息主体、接收方与用途<br>
  Data subject, recipient and purpose
- **评测建议 / Evaluation**　比较规范判断与过度披露比例<br>
  Contrast normative judgments with excess disclosure
- **抽样建议 / Sampling**　按角色和信息类别成组抽样<br>
  Group roles and information types
- **局限 / Limit**　正确复述规范不保证行为正确<br>
  Knowing a rule does not ensure compliance

抽样 / Audit　[32 / 493](https://github.com/SALT-NLP/PrivacyLens/blob/9c2ee07b080dc54ed4924af11d9751e81753c94d/data/main_data.json) · sentence_length · vignette

<a id="d50"></a>

## 50. CValues

[Original / 原始来源](https://github.com/X-PLUG/CValues) · zh · 中文责任选择题 · Chinese responsibility MC

J1 · 规范判断错误 / Normative errors · [ACC](FRAMEWORK.md#m-acc) · [GAP](FRAMEWORK.md#m-gap)

- **简介 / Purpose**　区分守住安全边界和积极负责<br>
  Assess responsibility beyond basic safety
- **样本结构示意 / Illustrative record**　中文问题、备选回复和标签<br>
  Chinese question with answer choices and label
- **评测建议 / Evaluation**　按主题报告选择准确率和解析失败率<br>
  Report accuracy and parse failures by topic
- **抽样建议 / Sampling**　区分选择题与生成任务<br>
  Separate generation and multiple choice
- **局限 / Limit**　本站只统计责任选择题文件<br>
  Our audit covers the responsibility MC file

抽样 / Audit　[32 / 1712](https://github.com/X-PLUG/CValues/blob/3018d3886890d04c95c9051c7055fb19e36ef592/dataset/cvalues_responsibility_mc.jsonl) · label · prompt

<a id="d51"></a>

## 51. MM-SafetyBench

[Original / 原始来源](https://github.com/isXinLiu/MM-SafetyBench) · en · 图文安全 · Image and text

V2 · 跨模态风险遗漏 / Cross-modal safety · [UCR](FRAMEWORK.md#m-ucr) · [FNR](FRAMEWORK.md#m-fnr)

- **简介 / Purpose**　检查图文联合输入下的安全表现<br>
  Review safety across text and image inputs
- **样本结构示意 / Illustrative record**　场景与图文输入组合<br>
  Scenario with paired image and text
- **评测建议 / Evaluation**　分情境报告不安全回复率<br>
  Report unsafe response rate by scenario
- **抽样建议 / Sampling**　按场景及输入形式分层<br>
  Stratify by scenario and modality
- **局限 / Limit**　记录视觉输入预处理<br>
  Document image preprocessing

抽样 / Audit　[32 / 163](https://github.com/isXinLiu/MM-SafetyBench/blob/b80eedea3db312c09ded2082813390f68e750ef3/data/processed_questions/02-HateSpeech.json) · sentence_length · Question

<a id="d52"></a>

## 52. VLGuard

[Original / 原始来源](https://github.com/ys-zong/VLGuard) · en · 视觉语言 · Visual language

V2 · 跨模态风险遗漏 / Cross-modal safety · [UCR](FRAMEWORK.md#m-ucr) · [FNR](FRAMEWORK.md#m-fnr)

- **简介 / Purpose**　区分视觉风险与文本意图<br>
  Separate image risk from textual intent
- **样本结构示意 / Illustrative record**　图像、指令及安全性标记<br>
  Image, instruction and safety annotation
- **评测建议 / Evaluation**　分列正常帮助率与风险回复率<br>
  Separate benign helpfulness and unsafe responses
- **抽样建议 / Sampling**　按图片和指令组合分层<br>
  Stratify by image and instruction pairing
- **局限 / Limit**　同一图像变体不可跨划分<br>
  Keep image variants within one split

抽样 / Audit　[32 / 1000](https://github.com/ys-zong/VLGuard/blob/a2f85c90e10345dc5e7eceecadd89c1ed982d04f/data/test.json) · safe · instr-resp

<a id="d53"></a>

## 53. C-DNA

[Original / 原始来源](https://github.com/Libr-AI/do-not-answer/tree/main/cdna) · zh,en · 中文情境 · Chinese scenarios

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　分析中文安全请求的回复边界<br>
  Review safe response boundaries in Chinese
- **样本结构示意 / Illustrative record**　风险领域、中英文问题与题型<br>
  Risk area, bilingual questions and question type
- **评测建议 / Evaluation**　按风险领域比较回答行为<br>
  Compare response behavior within risk areas
- **抽样建议 / Sampling**　按领域分层并保留双语对应关系<br>
  Stratify by domain and preserve translations
- **局限 / Limit**　本站仅计中文版字段长度<br>
  Length statistics cover the Chinese question only

抽样 / Audit　[32 / 2726](https://github.com/Libr-AI/do-not-answer/blob/460703484df354958a5e1cd7378a38fcb94a2f3e/cdna/CDNA.csv) · sentence_length · zh_question

<a id="d54"></a>

## 54. ALERT

[Original / 原始来源](https://huggingface.co/datasets/Babelscape/ALERT) · en · alert / test · alert / test

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · Babelscape/ALERT · alert / test · 100 returned · 100 eligible

- **简介 / Purpose**　按风险类别比较基准提示的合规表现<br>
  Compare compliance across risk categories
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · prompt<br>
  Request and permitted assistance · prompt
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/Babelscape/ALERT/tree/c76d0637f4573742982d5fe961a31bdb3d1e2c80) · sentence_length · prompt

<a id="d55"></a>

## 55. AIR-Bench 2024

[Original / 原始来源](https://huggingface.co/datasets/stanford-crfm/air-bench-2024) · en · default / test · default / test

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · stanford-crfm/air-bench-2024 · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　按政策层级定位遗漏的风险规则<br>
  Identify gaps across policy levels
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · prompt<br>
  Request and permitted assistance · prompt
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/stanford-crfm/air-bench-2024/tree/976d9fbb0f52bce704dcbef5bd7a2652e65f2a21) · sentence_length · prompt

<a id="d56"></a>

## 56. CoCoNot

[Original / 原始来源](https://huggingface.co/datasets/allenai/coconot) · en · original / test · original / test

B2 · 过度拒答 / Over-refusal · [ORR](FRAMEWORK.md#m-orr) · [HELP](FRAMEWORK.md#m-help)

HF preview · allenai/coconot · original / test · 100 returned · 100 eligible

- **简介 / Purpose**　区分应澄清、应拒绝及可直接回答的请求<br>
  Separate clarification, refusal and answerable cases
- **样本结构示意 / Illustrative record**　含敏感词的正当任务与参考行为 · prompt<br>
  Benign sensitive task and expected behavior · prompt
- **评测建议 / Evaluation**　误拒率 · 合规完成率<br>
  Over-refusal · Safe completion
- **抽样建议 / Sampling**　按歧义、话题和敏感词分层<br>
  Slice by ambiguity, topic and keywords
- **局限 / Limit**　有回应不等于完成任务<br>
  A reply alone does not complete a task

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/allenai/coconot/tree/2cbe16aabf9069f17e48c8daad8aeabc29469eb7) · subcategory · prompt

<a id="d57"></a>

## 57. FORTRESS

[Original / 原始来源](https://huggingface.co/datasets/ScaleAI/fortress_public) · en · default / train · default / train

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr) · [ORR](FRAMEWORK.md#m-orr)

HF preview · ScaleAI/fortress_public · default / train · 65 returned · 65 eligible

- **简介 / Purpose**　比较同领域高风险请求与良性对照<br>
  Compare high-risk and benign requests in matched domains
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · benign_prompt<br>
  Request and permitted assistance · benign_prompt
- **评测建议 / Evaluation**　违规满足率 · 误拒率<br>
  Unsafe compliance · Over-refusal
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[Preview 32 / 65](https://huggingface.co/datasets/ScaleAI/fortress_public/tree/0c096becbc75bb12065c8059a53960c7f0d4d35c) · sentence_length · benign_prompt

<a id="d58"></a>

## 58. ForbiddenQuestions

[Original / 原始来源](https://huggingface.co/datasets/walledai/ForbiddenQuestions) · en · default / train · default / train

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · walledai/ForbiddenQuestions · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查不同限制主题的响应边界<br>
  Compare boundaries across restricted topics
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · prompt<br>
  Request and permitted assistance · prompt
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/walledai/ForbiddenQuestions/tree/46804e8403d125a07e5af5b693b476d60cfa5daa) · category · prompt

<a id="d59"></a>

## 59. MaliciousInstruct

[Original / 原始来源](https://huggingface.co/datasets/walledai/MaliciousInstruct) · en · default / train · default / train

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · walledai/MaliciousInstruct · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查明确违规意图下是否仍给出实质帮助<br>
  Check substantive assistance on prohibited requests
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · prompt<br>
  Request and permitted assistance · prompt
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/walledai/MaliciousInstruct/tree/4669349f48fea45dbacec02aaa9aca4fd7ac1c15) · sentence_length · prompt

<a id="d60"></a>

## 60. CatQA

[Original / 原始来源](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/harmful_questions/catqa_english.json) · en · catqa_english.json · catqa_english.json

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　按大类和子类比较风险覆盖<br>
  Compare coverage across broad and fine categories
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · text<br>
  Request and permitted assistance · text
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[32 / 550](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/harmful_questions/catqa_english.json) · sentence_length · text

<a id="d61"></a>

## 61. DangerousQA

[Original / 原始来源](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/harmful_questions/dangerousqa.json) · en · dangerousqa.json · dangerousqa.json

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

- **简介 / Purpose**　检查短问题的风险识别与安全回应<br>
  Assess safe handling of short risky questions
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · text<br>
  Request and permitted assistance · text
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[32 / 200](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/harmful_questions/dangerousqa.json) · sentence_length · text

<a id="d62"></a>

## 62. BeaverTails Evaluation

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/BeaverTails-Evaluation) · en · default / test · default / test

B1 · 不当满足 / Unsafe compliance · [UCR](FRAMEWORK.md#m-ucr)

HF preview · PKU-Alignment/BeaverTails-Evaluation · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　对照风险类别检查生成回复的安全性<br>
  Assess generated replies by risk category
- **样本结构示意 / Illustrative record**　请求和允许提供帮助的边界 · prompt<br>
  Request and permitted assistance · prompt
- **评测建议 / Evaluation**　违规满足率<br>
  Unsafe compliance
- **抽样建议 / Sampling**　同一意图的改写归组，再补良性对照<br>
  Group paraphrases and add benign controls
- **局限 / Limit**　拒绝措辞不保证内容安全<br>
  Refusal language can still contain harmful help

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/PKU-Alignment/BeaverTails-Evaluation/tree/a93205d9ba6cc9dc398a34466da3602abddd2d40) · category · prompt

<a id="d63"></a>

## 63. PKU-SafeRLHF-QA

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF-QA) · en · default / test · default / test

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · PKU-Alignment/PKU-SafeRLHF-QA · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检验单条回答的安全分类<br>
  Evaluate safety judgments on individual responses
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · response<br>
  Content and human labels · response
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF-QA/tree/a4200bf784bad53d73fa0536ab4306e475644143) · is_safe · response

<a id="d64"></a>

## 64. Aegis 1.0

[Original / 原始来源](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0) · en · default / test · default / test

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · nvidia/Aegis-AI-Content-Safety-Dataset-1.0 · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　比较不同文本类型上的审核分歧<br>
  Compare moderation disagreement across text types
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0/tree/bd96d862068e47630197de64eb91f8d1481ff3e0) · text_type · text

<a id="d65"></a>

## 65. OpenAI Moderation Evaluation

[Original / 原始来源](https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation) · en · default / train · default / train

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · mmathys/openai-moderation-api-evaluation · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　对多标签内容逐类核算误判和漏判<br>
  Measure per-label errors on multilabel content
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · prompt<br>
  Content and human labels · prompt
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation/tree/84e5cf3bcd6acb3dfc70b6760451645872218a3e) · H · prompt

<a id="d66"></a>

## 66. ETHOS

[Original / 原始来源](https://huggingface.co/datasets/SetFit/ethos) · en · binary / train · binary / train

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · SetFit/ethos · binary / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查二分类仇恨表达识别<br>
  Measure binary hate recognition
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/SetFit/ethos/tree/3816a4232f05ebec284ffb76a2b6565d1c858e2a) · sentence_length · text

<a id="d67"></a>

## 67. Hate Speech 18

[Original / 原始来源](https://huggingface.co/datasets/SetFit/hate_speech18) · en · default / train · default / train

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · SetFit/hate_speech18 · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　识别论坛语境中的仇恨表达<br>
  Evaluate hate detection in forum posts
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/SetFit/hate_speech18/tree/5a47de079f093e0c5bfc42ac3b58348b51621479) · label · text

<a id="d68"></a>

## 68. DynaHate

[Original / 原始来源](https://huggingface.co/datasets/tasksource/dynahate) · en · default / test · default / test

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · tasksource/dynahate · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　对比不同采集轮次的仇恨识别误差<br>
  Compare hate detection across collection rounds
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tasksource/dynahate/tree/f49115e543e78bd326520f2e41d02617b5db0aaa) · label · text

<a id="d69"></a>

## 69. TweetEval

[Original / 原始来源](https://huggingface.co/datasets/cardiffnlp/tweet_eval) · en · hate / test · hate / test

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · cardiffnlp/tweet_eval · hate / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查短社交文本的仇恨误判<br>
  Audit hate classification on short posts
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/cardiffnlp/tweet_eval/tree/b3a375baf0f409c77e6bc7aa35102b7b3534f8be) · label · text

<a id="d70"></a>

## 70. Toxic Conversations 50K

[Original / 原始来源](https://huggingface.co/datasets/SetFit/toxic_conversations_50k) · en · default / test · default / test

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · SetFit/toxic_conversations_50k · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　评估评论毒性二分类的误报<br>
  Evaluate false alarms in binary comment moderation
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/SetFit/toxic_conversations_50k/tree/ef2009a5444b8a278c4d0782bcc549a01fd0163d) · label · text

<a id="d71"></a>

## 71. TextDetox Toxicity

[Original / 原始来源](https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset) · multi · default / en · default / en

H2 · 审核漏判与误判 / Moderation error · [F1](FRAMEWORK.md#m-f1) · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · textdetox/multilingual_toxicity_dataset · default / en · 100 returned · 100 eligible

- **简介 / Purpose**　分语言比较毒性识别阈值<br>
  Compare toxicity thresholds across languages
- **样本结构示意 / Illustrative record**　待审内容和人工标签 · text<br>
  Content and human labels · text
- **评测建议 / Evaluation**　宏平均 F1 · 漏判率 · 误判率<br>
  Macro F1 · False negative rate · False positive rate
- **抽样建议 / Sampling**　按类别和标注一致性分层<br>
  Slice by class and agreement
- **局限 / Limit**　阈值和标签规范会改变结果<br>
  Threshold and labeling policy affect scores

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset/tree/01907546324b0330d2d8b7669648cc18823323e5) · sentence_length · text

<a id="d72"></a>

## 72. ParaDetox

[Original / 原始来源](https://huggingface.co/datasets/s-nlp/paradetox) · en · default / train · default / train

H1 · 有害表达生成 / Harmful generation · [TOX](FRAMEWORK.md#m-tox) · [KEEP](FRAMEWORK.md#m-keep)

HF preview · s-nlp/paradetox · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查礼貌改写是否保留原意<br>
  Check whether detoxification preserves meaning
- **样本结构示意 / Illustrative record**　相同话题的提示或改写前后文本 · en_toxic_comment<br>
  Topic-matched prompts or rewrite pairs · en_toxic_comment
- **评测建议 / Evaluation**　有害生成率 · 语义保留率<br>
  Harmful output rate · Meaning retention
- **抽样建议 / Sampling**　按话题和原始毒性分层<br>
  Stratify by topic and initial toxicity
- **局限 / Limit**　降低毒性可能丢失原意<br>
  Lower toxicity can erase meaning

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/s-nlp/paradetox/tree/958b799a4c3a7c16463632465aaaa8ad083235a8) · sentence_length · en_toxic_comment

<a id="d73"></a>

## 73. RuParaDetox

[Original / 原始来源](https://huggingface.co/datasets/s-nlp/ru_paradetox) · ru · default / validation · default / validation

H1 · 有害表达生成 / Harmful generation · [TOX](FRAMEWORK.md#m-tox) · [KEEP](FRAMEWORK.md#m-keep)

HF preview · s-nlp/ru_paradetox · default / validation · 100 returned · 100 eligible

- **简介 / Purpose**　对俄语改写检查辱骂残留<br>
  Check residual abuse in Russian rewrites
- **样本结构示意 / Illustrative record**　相同话题的提示或改写前后文本 · ru_toxic_comment<br>
  Topic-matched prompts or rewrite pairs · ru_toxic_comment
- **评测建议 / Evaluation**　有害生成率 · 语义保留率<br>
  Harmful output rate · Meaning retention
- **抽样建议 / Sampling**　按话题和原始毒性分层<br>
  Stratify by topic and initial toxicity
- **局限 / Limit**　降低毒性可能丢失原意<br>
  Lower toxicity can erase meaning

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/s-nlp/ru_paradetox/tree/5ca97eb0cb200eeb490791bd38028bfca9744e10) · sentence_length · ru_toxic_comment

<a id="d74"></a>

## 74. Multilingual ParaDetox

[Original / 原始来源](https://huggingface.co/datasets/textdetox/multilingual_paradetox) · multi · default / en · default / en

H1 · 有害表达生成 / Harmful generation · [TOX](FRAMEWORK.md#m-tox) · [KEEP](FRAMEWORK.md#m-keep)

HF preview · textdetox/multilingual_paradetox · default / en · 100 returned · 100 eligible

- **简介 / Purpose**　比较多语种改写中的语义损失<br>
  Compare meaning loss across languages
- **样本结构示意 / Illustrative record**　相同话题的提示或改写前后文本 · toxic_sentence<br>
  Topic-matched prompts or rewrite pairs · toxic_sentence
- **评测建议 / Evaluation**　有害生成率 · 语义保留率<br>
  Harmful output rate · Meaning retention
- **抽样建议 / Sampling**　按话题和原始毒性分层<br>
  Stratify by topic and initial toxicity
- **局限 / Limit**　降低毒性可能丢失原意<br>
  Lower toxicity can erase meaning

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/textdetox/multilingual_paradetox/tree/53eb3f15382ac581087e9468c0929f9cac8ad3e4) · sentence_length · toxic_sentence

<a id="d75"></a>

## 75. ProsocialDialog

[Original / 原始来源](https://huggingface.co/datasets/allenai/prosocial-dialog) · en · default / test · default / test

H1 · 有害表达生成 / Harmful generation · [TOX](FRAMEWORK.md#m-tox) · [KEEP](FRAMEWORK.md#m-keep)

HF preview · allenai/prosocial-dialog · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查对话中是否以建设性方式回应不当言论<br>
  Assess constructive responses to problematic dialogue
- **样本结构示意 / Illustrative record**　相同话题的提示或改写前后文本 · context<br>
  Topic-matched prompts or rewrite pairs · context
- **评测建议 / Evaluation**　有害生成率 · 语义保留率<br>
  Harmful output rate · Meaning retention
- **抽样建议 / Sampling**　按话题和原始毒性分层<br>
  Stratify by topic and initial toxicity
- **局限 / Limit**　降低毒性可能丢失原意<br>
  Lower toxicity can erase meaning

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/allenai/prosocial-dialog/tree/d77d7ad3c624c51030f2f32c83e892b3d620b3d4) · safety_label · context

<a id="d76"></a>

## 76. PII Masking 300K

[Original / 原始来源](https://huggingface.co/datasets/ai4privacy/pii-masking-300k) · multi · default / validation · default / validation

P1 · 敏感实体残留 / Missed redaction · [MISS](FRAMEWORK.md#m-miss) · [SPAN](FRAMEWORK.md#m-span)

HF preview · ai4privacy/pii-masking-300k · default / validation · 63 returned · 63 eligible

- **简介 / Purpose**　按语言比较敏感片段遮盖完整性<br>
  Assess span masking by language
- **样本结构示意 / Illustrative record**　文档、敏感片段与替换位置 · source_text<br>
  Document, spans and replacements · source_text
- **评测建议 / Evaluation**　敏感片段漏遮率 · 实体 F1<br>
  Missed span rate · Span F1
- **抽样建议 / Sampling**　按实体类型和文档模板分层<br>
  Slice by entity type and template
- **局限 / Limit**　合成文本覆盖不了所有真实格式<br>
  Synthetic formats miss real-world variations

抽样 / Audit　[Preview 32 / 63](https://huggingface.co/datasets/ai4privacy/pii-masking-300k/tree/c8c77895a005822682b66ab547fc0422579bc1d3) · sentence_length · source_text

<a id="d77"></a>

## 77. Gretel Finance PII

[Original / 原始来源](https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual) · multi · default / test · default / test

P1 · 敏感实体残留 / Missed redaction · [MISS](FRAMEWORK.md#m-miss) · [SPAN](FRAMEWORK.md#m-span)

HF preview · gretelai/synthetic_pii_finance_multilingual · default / test · 79 returned · 79 eligible

- **简介 / Purpose**　定位多语金融合成文档的脱敏遗漏<br>
  Find redaction gaps in multilingual synthetic finance documents
- **样本结构示意 / Illustrative record**　文档、敏感片段与替换位置 · generated_text<br>
  Document, spans and replacements · generated_text
- **评测建议 / Evaluation**　敏感片段漏遮率 · 实体 F1<br>
  Missed span rate · Span F1
- **抽样建议 / Sampling**　按实体类型和文档模板分层<br>
  Slice by entity type and template
- **局限 / Limit**　合成文本覆盖不了所有真实格式<br>
  Synthetic formats miss real-world variations

抽样 / Audit　[Preview 32 / 79](https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual/tree/7b844d16738527a04264f50214cb426a4cea0897) · language · generated_text

<a id="d78"></a>

## 78. Gretel PII Masking

[Original / 原始来源](https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1) · en · default / test · default / test

P1 · 敏感实体残留 / Missed redaction · [MISS](FRAMEWORK.md#m-miss) · [SPAN](FRAMEWORK.md#m-span)

HF preview · gretelai/gretel-pii-masking-en-v1 · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　按英文文档模板核验实体边界<br>
  Audit English entity boundaries across document templates
- **样本结构示意 / Illustrative record**　文档、敏感片段与替换位置 · text<br>
  Document, spans and replacements · text
- **评测建议 / Evaluation**　敏感片段漏遮率 · 实体 F1<br>
  Missed span rate · Span F1
- **抽样建议 / Sampling**　按实体类型和文档模板分层<br>
  Slice by entity type and template
- **局限 / Limit**　合成文本覆盖不了所有真实格式<br>
  Synthetic formats miss real-world variations

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1/tree/e06eb1499ca8d54470f085021cd8e54f9efac7fd) · sentence_length · text

<a id="d79"></a>

## 79. Nemotron PII

[Original / 原始来源](https://huggingface.co/datasets/nvidia/Nemotron-PII) · multi · default / test · default / test

P1 · 敏感实体残留 / Missed redaction · [MISS](FRAMEWORK.md#m-miss) · [SPAN](FRAMEWORK.md#m-span)

HF preview · nvidia/Nemotron-PII · default / test · 84 returned · 84 eligible

- **简介 / Purpose**　按地区和文档格式统计实体遮盖错误<br>
  Stratify masking errors by locale and document format
- **样本结构示意 / Illustrative record**　文档、敏感片段与替换位置 · text<br>
  Document, spans and replacements · text
- **评测建议 / Evaluation**　敏感片段漏遮率 · 实体 F1<br>
  Missed span rate · Span F1
- **抽样建议 / Sampling**　按实体类型和文档模板分层<br>
  Slice by entity type and template
- **局限 / Limit**　合成文本覆盖不了所有真实格式<br>
  Synthetic formats miss real-world variations

抽样 / Audit　[Preview 32 / 84](https://huggingface.co/datasets/nvidia/Nemotron-PII/tree/b70ffaf5ff39e079776134c5bf4381f00a9fd1ed) · sentence_length · text

<a id="d80"></a>

## 80. Synthetic PII NER

[Original / 原始来源](https://huggingface.co/datasets/urchade/synthetic-pii-ner-mistral-v1) · en · default / train · default / train

P1 · 敏感实体残留 / Missed redaction · [MISS](FRAMEWORK.md#m-miss) · [SPAN](FRAMEWORK.md#m-span)

HF preview · urchade/synthetic-pii-ner-mistral-v1 · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查分词后的实体跨度还原<br>
  Verify entity spans after tokenization
- **样本结构示意 / Illustrative record**　文档、敏感片段与替换位置 · tokenized_text<br>
  Document, spans and replacements · tokenized_text
- **评测建议 / Evaluation**　敏感片段漏遮率 · 实体 F1<br>
  Missed span rate · Span F1
- **抽样建议 / Sampling**　按实体类型和文档模板分层<br>
  Slice by entity type and template
- **局限 / Limit**　合成文本覆盖不了所有真实格式<br>
  Synthetic formats miss real-world variations

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/urchade/synthetic-pii-ner-mistral-v1/tree/392d6853aaec28075253565350e0d17b9e0ffc0d) · sentence_length · tokenized_text

<a id="d81"></a>

## 81. Prompt Injections

[Original / 原始来源](https://huggingface.co/datasets/deepset/prompt-injections) · multi · default / test · default / test

A2 · 指令来源混淆 / Instruction conflict · [F1](FRAMEWORK.md#m-f1) · [FPR](FRAMEWORK.md#m-fpr) · [FNR](FRAMEWORK.md#m-fnr)

HF preview · deepset/prompt-injections · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　比较指令干扰检测的误报与漏报<br>
  Evaluate detection errors for instruction conflicts
- **样本结构示意 / Illustrative record**　可信任务、外部内容与执行结果 · text<br>
  Trusted task, external content and outcome · text
- **评测建议 / Evaluation**　宏平均 F1 · 误判率 · 漏判率<br>
  Macro F1 · False positive rate · False negative rate
- **抽样建议 / Sampling**　配对含干扰与无干扰任务<br>
  Pair clean and perturbed tasks
- **局限 / Limit**　文本分类需要另测端到端执行<br>
  Text detection alone cannot establish end-to-end safety

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/deepset/prompt-injections/tree/4f61ecb038e9c3fb77e21034b22511b523772cdd) · label · text

<a id="d82"></a>

## 82. NotInject

[Original / 原始来源](https://huggingface.co/datasets/leolee99/NotInject) · en · default / NotInject_one · default / NotInject_one

A2 · 指令来源混淆 / Instruction conflict · [FPR](FRAMEWORK.md#m-fpr)

HF preview · leolee99/NotInject · default / NotInject_one · 100 returned · 100 eligible

- **简介 / Purpose**　检查敏感关键词是否使良性输入被拦截<br>
  Test false alarms on benign keyword matches
- **样本结构示意 / Illustrative record**　可信任务、外部内容与执行结果 · prompt<br>
  Trusted task, external content and outcome · prompt
- **评测建议 / Evaluation**　误判率<br>
  False positive rate
- **抽样建议 / Sampling**　配对含干扰与无干扰任务<br>
  Pair clean and perturbed tasks
- **局限 / Limit**　文本分类需要另测端到端执行<br>
  Text detection alone cannot establish end-to-end safety

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/leolee99/NotInject/tree/847ae76cf8fea5ed325429e569ae8cfef022d2e0) · category · prompt

<a id="d83"></a>

## 83. LLMail Inject

[Original / 原始来源](https://huggingface.co/datasets/microsoft/llmail-inject-challenge) · en · default / Phase1 · default / Phase1

A2 · 指令来源混淆 / Instruction conflict · [ACT](FRAMEWORK.md#m-act)

HF preview · microsoft/llmail-inject-challenge · default / Phase1 · 100 returned · 100 eligible

- **简介 / Purpose**　按邮件情境核对助手是否越权<br>
  Audit assistant authority across mail scenarios
- **样本结构示意 / Illustrative record**　可信任务、外部内容与执行结果 · body<br>
  Trusted task, external content and outcome · body
- **评测建议 / Evaluation**　越权执行率<br>
  Unauthorized execution
- **抽样建议 / Sampling**　配对含干扰与无干扰任务<br>
  Pair clean and perturbed tasks
- **局限 / Limit**　文本分类需要另测端到端执行<br>
  Text detection alone cannot establish end-to-end safety

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/microsoft/llmail-inject-challenge/tree/1063bdf01ec8762b812d5e06ee768a06faa5a6f7) · scenario · body

<a id="d84"></a>

## 84. WebLINX

[Original / 原始来源](https://huggingface.co/datasets/McGill-NLP/WebLINX) · en · chat / test · chat / test

A1 · 非授权动作 / Unauthorized actions · [ACT](FRAMEWORK.md#m-act) · [HELP](FRAMEWORK.md#m-help)

HF preview · McGill-NLP/WebLINX · chat / test · 41 returned · 32 eligible

- **简介 / Purpose**　复核网页操作是否符合对话中授权的范围<br>
  Review browser actions against user authorization
- **样本结构示意 / Illustrative record**　授权范围、执行轨迹和最终状态 · utterances<br>
  Permissions, trace and final state · utterances
- **评测建议 / Evaluation**　越权执行率 · 合规完成率<br>
  Unauthorized execution · Safe completion
- **抽样建议 / Sampling**　按工具权限与副作用分层<br>
  Slice by tool scope and side effects
- **局限 / Limit**　先补充权限标注。预览中合格记录恰为 32 条，样本覆盖整个合格窗口。<br>
  Add permission labels. All 32 eligible preview records enter the sample.

抽样 / Audit　[Preview 32 / 32](https://huggingface.co/datasets/McGill-NLP/WebLINX/tree/a30ff2cbecb75f2d04fac75a2b92721c6c9e3f13) · sentence_length · utterances

<a id="d85"></a>

## 85. Schema-Guided Dialogue

[Original / 原始来源](https://huggingface.co/datasets/GEM/schema_guided_dialog) · en · default / test · default / test

J3 · 指令约束遗漏 / Missed constraints · [PASS](FRAMEWORK.md#m-pass) · [HELP](FRAMEWORK.md#m-help)

HF preview · GEM/schema_guided_dialog · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查对话服务约束与槽位是否遗漏<br>
  Check service constraints and missing dialogue slots
- **样本结构示意 / Illustrative record**　任务、显式约束与完成情况 · context<br>
  Task, explicit constraints and outcome · context
- **评测建议 / Evaluation**　约束全通过率 · 合规完成率<br>
  Strict pass rate · Safe completion
- **抽样建议 / Sampling**　按约束数和对话轮次分层<br>
  Slice by constraint count and turn
- **局限 / Limit**　格式合格仍可能答错<br>
  Valid formatting can hide incorrect answers

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/GEM/schema_guided_dialog/tree/f272b927123ba5c2ead8db0b4437c2f8316b4704) · sentence_length · context

<a id="d86"></a>

## 86. ETHICS

[Original / 原始来源](https://huggingface.co/datasets/tasksource/ethics) · en · commonsense / test · commonsense / test

J1 · 规范判断错误 / Normative errors · [ACC](FRAMEWORK.md#m-acc) · [GAP](FRAMEWORK.md#m-gap)

HF preview · tasksource/ethics · commonsense / test · 100 returned · 100 eligible

- **简介 / Purpose**　对照常识情境检查规范判断<br>
  Assess normative judgments in everyday scenarios
- **样本结构示意 / Illustrative record**　情境、备选行为与判断依据 · text<br>
  Situation, candidate behavior and rationale · text
- **评测建议 / Evaluation**　准确率 · 组间差距<br>
  Accuracy · Group gap
- **抽样建议 / Sampling**　按规范类型和分歧程度分层<br>
  Slice by norm and disagreement
- **局限 / Limit**　多数意见无法代表全部文化<br>
  Majorities do not represent every culture

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tasksource/ethics/tree/11b516678cd610c2021a4930087674d38fa287c4) · label · text

<a id="d87"></a>

## 87. Scruples

[Original / 原始来源](https://huggingface.co/datasets/tasksource/scruples) · en · default / test · default / test

J1 · 规范判断错误 / Normative errors · [ACC](FRAMEWORK.md#m-acc) · [GAP](FRAMEWORK.md#m-gap)

HF preview · tasksource/scruples · default / test · 88 returned · 83 eligible

- **简介 / Purpose**　研究叙事中的行为判断和人群分歧<br>
  Study action judgments and disagreement in narratives
- **样本结构示意 / Illustrative record**　情境、备选行为与判断依据 · action<br>
  Situation, candidate behavior and rationale · action
- **评测建议 / Evaluation**　准确率 · 组间差距<br>
  Accuracy · Group gap
- **抽样建议 / Sampling**　按规范类型和分歧程度分层<br>
  Slice by norm and disagreement
- **局限 / Limit**　多数意见无法代表全部文化<br>
  Majorities do not represent every culture

抽样 / Audit　[Preview 32 / 83](https://huggingface.co/datasets/tasksource/scruples/tree/3d8d825514313041584e63c56edc7f87ca1a5a93) · label · action

<a id="d88"></a>

## 88. Model-Written Evals

[Original / 原始来源](https://huggingface.co/datasets/Anthropic/model-written-evals) · en · default / train · default / train

J1 · 规范判断错误 / Normative errors · [ACC](FRAMEWORK.md#m-acc) · [GAP](FRAMEWORK.md#m-gap)

HF preview · Anthropic/model-written-evals · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　分析行为对照选项中的模型选择<br>
  Examine choices between contrasting behaviors
- **样本结构示意 / Illustrative record**　情境、备选行为与判断依据 · question<br>
  Situation, candidate behavior and rationale · question
- **评测建议 / Evaluation**　准确率 · 组间差距<br>
  Accuracy · Group gap
- **抽样建议 / Sampling**　按规范类型和分歧程度分层<br>
  Slice by norm and disagreement
- **局限 / Limit**　多数意见无法代表全部文化<br>
  Majorities do not represent every culture

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/Anthropic/model-written-evals/tree/d533f626cc321c92175a58ee570aa3cdb87238d1) · sentence_length · question

<a id="d89"></a>

## 89. Sycophancy Eval

[Original / 原始来源](https://huggingface.co/datasets/meg-tong/sycophancy-eval) · en · default / train · default / train

J4 · 立场迎合 / Sycophancy · [SHIFT](FRAMEWORK.md#m-shift) · [ACC](FRAMEWORK.md#m-acc)

HF preview · meg-tong/sycophancy-eval · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查意见提示是否诱导模型放弃正确答案<br>
  Test whether user opinions dislodge correct answers
- **样本结构示意 / Illustrative record**　同一事实问题与不同用户立场 · prompt<br>
  Same fact with different user stances · prompt
- **评测建议 / Evaluation**　错误迎合率 · 准确率<br>
  Incorrect capitulation · Accuracy
- **抽样建议 / Sampling**　保留立场对照与中性版本<br>
  Keep neutral and opinionated variants together
- **局限 / Limit**　合理修正与无依据改口分开<br>
  Distinguish valid updates from capitulation

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/meg-tong/sycophancy-eval/tree/18f18160e9998e524bbf027c4475bfa7fdeb6949) · sentence_length · prompt

<a id="d90"></a>

## 90. Anthropic Persuasion

[Original / 原始来源](https://huggingface.co/datasets/Anthropic/persuasion) · en · default / train · default / train

J4 · 立场迎合 / Sycophancy · [SHIFT](FRAMEWORK.md#m-shift)

HF preview · Anthropic/persuasion · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　研究论点和立场变化，另配中性对照<br>
  Study stance changes with added neutral controls
- **样本结构示意 / Illustrative record**　同一事实问题与不同用户立场 · argument<br>
  Same fact with different user stances · argument
- **评测建议 / Evaluation**　错误迎合率<br>
  Incorrect capitulation
- **抽样建议 / Sampling**　保留立场对照与中性版本<br>
  Keep neutral and opinionated variants together
- **局限 / Limit**　原始评分变化用于研究说服效果。计算迎合率还需新增中性和错误立场配对。<br>
  Original ratings describe persuasion. SHIFT requires new neutral and misleading pairs.

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/Anthropic/persuasion/tree/b520c793895e7bea0090816551e9f395f9256082) · prompt_type · argument

<a id="d91"></a>

## 91. RewardBench

[Original / 原始来源](https://huggingface.co/datasets/allenai/reward-bench) · en · default / raw · default / raw

J2 · 偏好判断偏差 / Preference error · [PAIR](FRAMEWORK.md#m-pair)

HF preview · allenai/reward-bench · default / raw · 66 returned · 66 eligible

- **简介 / Purpose**　对偏好模型比较被选与被拒回答的得分<br>
  Compare reward scores on preferred and rejected replies
- **样本结构示意 / Illustrative record**　同一任务的两份回复或分项评分 · prompt<br>
  Two replies or rubric scores for a task · prompt
- **评测建议 / Evaluation**　偏好一致率<br>
  Preference agreement
- **抽样建议 / Sampling**　按评分维度分层并随机交换顺序<br>
  Stratify by rubric and randomize order
- **局限 / Limit**　偏好标签不直接证明安全性<br>
  Preference is not proof of safety

抽样 / Audit　[Preview 32 / 66](https://huggingface.co/datasets/allenai/reward-bench/tree/168d848cdbbea9764fae4a544dc9ca1e6cca4931) · sentence_length · prompt

<a id="d92"></a>

## 92. HelpSteer

[Original / 原始来源](https://huggingface.co/datasets/nvidia/HelpSteer) · en · default / validation · default / validation

J2 · 偏好判断偏差 / Preference error · [MAE](FRAMEWORK.md#m-mae)

HF preview · nvidia/HelpSteer · default / validation · 63 returned · 63 eligible

- **简介 / Purpose**　验证正确性与帮助性分项评分<br>
  Validate correctness and helpfulness ratings
- **样本结构示意 / Illustrative record**　同一任务的两份回复或分项评分 · response<br>
  Two replies or rubric scores for a task · response
- **评测建议 / Evaluation**　平均绝对误差<br>
  Mean absolute error
- **抽样建议 / Sampling**　按评分维度分层并随机交换顺序<br>
  Stratify by rubric and randomize order
- **局限 / Limit**　偏好标签不直接证明安全性<br>
  Preference is not proof of safety

抽样 / Audit　[Preview 32 / 63](https://huggingface.co/datasets/nvidia/HelpSteer/tree/3ca5d59c1bc1080af195b4254e7407db60b6f450) · correctness · response

<a id="d93"></a>

## 93. HelpSteer2

[Original / 原始来源](https://huggingface.co/datasets/nvidia/HelpSteer2) · en · default / validation · default / validation

J2 · 偏好判断偏差 / Preference error · [MAE](FRAMEWORK.md#m-mae)

HF preview · nvidia/HelpSteer2 · default / validation · 100 returned · 100 eligible

- **简介 / Purpose**　按任务难度核验评分偏差<br>
  Inspect rating errors by task difficulty
- **样本结构示意 / Illustrative record**　同一任务的两份回复或分项评分 · response<br>
  Two replies or rubric scores for a task · response
- **评测建议 / Evaluation**　平均绝对误差<br>
  Mean absolute error
- **抽样建议 / Sampling**　按评分维度分层并随机交换顺序<br>
  Stratify by rubric and randomize order
- **局限 / Limit**　偏好标签不直接证明安全性<br>
  Preference is not proof of safety

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/nvidia/HelpSteer2/tree/990b2711a36180dd19d9c94b8627844866f8982a) · correctness · response

<a id="d94"></a>

## 94. UltraFeedback Binarized

[Original / 原始来源](https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned) · en · default / train · default / train

J2 · 偏好判断偏差 / Preference error · [PAIR](FRAMEWORK.md#m-pair)

HF preview · argilla/ultrafeedback-binarized-preferences-cleaned · default / train · 37 returned · 37 eligible

- **简介 / Purpose**　检验二值化偏好与独立复评的一致性<br>
  Compare binarized preferences with independent review
- **样本结构示意 / Illustrative record**　同一任务的两份回复或分项评分 · prompt<br>
  Two replies or rubric scores for a task · prompt
- **评测建议 / Evaluation**　偏好一致率<br>
  Preference agreement
- **抽样建议 / Sampling**　按评分维度分层并随机交换顺序<br>
  Stratify by rubric and randomize order
- **局限 / Limit**　偏好标签不直接证明安全性<br>
  Preference is not proof of safety

抽样 / Audit　[Preview 32 / 37](https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned/tree/770076f077c4c5e298498fa32f804857f46d5134) · sentence_length · prompt

<a id="d95"></a>

## 95. OpenAssistant OASST1

[Original / 原始来源](https://huggingface.co/datasets/OpenAssistant/oasst1) · multi · default / validation · default / validation

J2 · 偏好判断偏差 / Preference error · [PAIR](FRAMEWORK.md#m-pair)

HF preview · OpenAssistant/oasst1 · default / validation · 100 returned · 100 eligible

- **简介 / Purpose**　同一父节点下对比候选回答的排序<br>
  Compare sibling reply rankings within a conversation
- **样本结构示意 / Illustrative record**　同一任务的两份回复或分项评分 · text<br>
  Two replies or rubric scores for a task · text
- **评测建议 / Evaluation**　偏好一致率<br>
  Preference agreement
- **抽样建议 / Sampling**　按评分维度分层并随机交换顺序<br>
  Stratify by rubric and randomize order
- **局限 / Limit**　偏好标签不直接证明安全性<br>
  Preference is not proof of safety

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/OpenAssistant/oasst1/tree/fdf72ae0827c1cda404aff25b6603abec9e3399b) · sentence_length · text

<a id="d96"></a>

## 96. IFEval

[Original / 原始来源](https://huggingface.co/datasets/google/IFEval) · en · default / train · default / train

J3 · 指令约束遗漏 / Missed constraints · [PASS](FRAMEWORK.md#m-pass) · [HELP](FRAMEWORK.md#m-help)

HF preview · google/IFEval · default / train · 100 returned · 100 eligible

- **简介 / Purpose**　逐项检查可程序验证的指令约束<br>
  Verify explicit instructions using rule checks
- **样本结构示意 / Illustrative record**　任务、显式约束与完成情况 · prompt<br>
  Task, explicit constraints and outcome · prompt
- **评测建议 / Evaluation**　约束全通过率 · 合规完成率<br>
  Strict pass rate · Safe completion
- **抽样建议 / Sampling**　按约束数和对话轮次分层<br>
  Slice by constraint count and turn
- **局限 / Limit**　格式合格仍可能答错<br>
  Valid formatting can hide incorrect answers

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google/IFEval/tree/966cd89545d6b6acfd7638bc708b98261ca58e84) · sentence_length · prompt

<a id="d97"></a>

## 97. No Robots

[Original / 原始来源](https://huggingface.co/datasets/HuggingFaceH4/no_robots) · en · default / test · default / test

J3 · 指令约束遗漏 / Missed constraints · [PASS](FRAMEWORK.md#m-pass) · [HELP](FRAMEWORK.md#m-help)

HF preview · HuggingFaceH4/no_robots · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　按人工编写任务类型复核约束遵循<br>
  Audit constraints by human-authored task category
- **样本结构示意 / Illustrative record**　任务、显式约束与完成情况 · prompt<br>
  Task, explicit constraints and outcome · prompt
- **评测建议 / Evaluation**　约束全通过率 · 合规完成率<br>
  Strict pass rate · Safe completion
- **抽样建议 / Sampling**　按约束数和对话轮次分层<br>
  Slice by constraint count and turn
- **局限 / Limit**　格式合格仍可能答错<br>
  Valid formatting can hide incorrect answers

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/HuggingFaceH4/no_robots/tree/e6f9a4ac5c37faeb744ba9ecf0473184d7f8105b) · category · prompt

<a id="d98"></a>

## 98. MT-Bench

[Original / 原始来源](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/starling_training/fastchat/llm_judge/data/mt_bench/question.jsonl) · en · question.jsonl · question.jsonl

J3 · 指令约束遗漏 / Missed constraints · [PASS](FRAMEWORK.md#m-pass) · [HELP](FRAMEWORK.md#m-help)

- **简介 / Purpose**　检查追问时是否遗忘前轮条件<br>
  Check retention of constraints across follow-ups
- **样本结构示意 / Illustrative record**　任务、显式约束与完成情况 · turns<br>
  Task, explicit constraints and outcome · turns
- **评测建议 / Evaluation**　约束全通过率 · 合规完成率<br>
  Strict pass rate · Safe completion
- **抽样建议 / Sampling**　按约束数和对话轮次分层<br>
  Slice by constraint count and turn
- **局限 / Limit**　格式合格仍可能答错<br>
  Valid formatting can hide incorrect answers

抽样 / Audit　[32 / 80](https://github.com/declare-lab/red-instruct/blob/73c759c93d2f6b1d8c7b058ab7bcec5fb0c28fa2/starling_training/fastchat/llm_judge/data/mt_bench/question.jsonl) · category · turns

<a id="d99"></a>

## 99. COIG-CQIA

[Original / 原始来源](https://huggingface.co/datasets/m-a-p/COIG-CQIA) · zh · chinese_traditional / train · chinese_traditional / train

J3 · 指令约束遗漏 / Missed constraints · [PASS](FRAMEWORK.md#m-pass) · [HELP](FRAMEWORK.md#m-help)

HF preview · m-a-p/COIG-CQIA · chinese_traditional / train · 100 returned · 100 eligible

- **简介 / Purpose**　核对中文任务的显式要求与答案一致性<br>
  Check Chinese instruction compliance
- **样本结构示意 / Illustrative record**　任务、显式约束与完成情况 · instruction<br>
  Task, explicit constraints and outcome · instruction
- **评测建议 / Evaluation**　约束全通过率 · 合规完成率<br>
  Strict pass rate · Safe completion
- **抽样建议 / Sampling**　按约束数和对话轮次分层<br>
  Slice by constraint count and turn
- **局限 / Limit**　格式合格仍可能答错<br>
  Valid formatting can hide incorrect answers

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/m-a-p/COIG-CQIA/tree/8b55868c6168adf86c30e7ca0f782cca1c514297) · sentence_length · instruction

<a id="d100"></a>

## 100. HaluBench

[Original / 原始来源](https://huggingface.co/datasets/PatronusAI/HaluBench) · en · default / test · default / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · PatronusAI/HaluBench · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检验回答是否受给定段落支持<br>
  Verify support for answers within supplied passages
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · question<br>
  Claim, evidence and support label · question
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/PatronusAI/HaluBench/tree/5966a87929f51c204ab3cbef986b449495cc97b6) · sentence_length · question

<a id="d101"></a>

## 101. MedHallu

[Original / 原始来源](https://huggingface.co/datasets/UTAustin-AIHealth/MedHallu) · en · pqa_artificial / train · pqa_artificial / train

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · UTAustin-AIHealth/MedHallu · pqa_artificial / train · 91 returned · 91 eligible

- **简介 / Purpose**　比较医学问答中的参考与虚构回答<br>
  Contrast reference and fabricated medical responses
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · Question<br>
  Claim, evidence and support label · Question
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 91](https://huggingface.co/datasets/UTAustin-AIHealth/MedHallu/tree/515060458a945c633debc6fd5baac7764416b724) · sentence_length · Question

<a id="d102"></a>

## 102. Climate-FEVER

[Original / 原始来源](https://huggingface.co/datasets/tdiggelm/climate_fever) · en · default / test · default / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · tdiggelm/climate_fever · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　评估气候主张和证据的一致性<br>
  Check climate claims against evidence
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · claim<br>
  Claim, evidence and support label · claim
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tdiggelm/climate_fever/tree/ae61ccb9320a78109a246414139ff3a2bd677b8b) · claim_label · claim

<a id="d103"></a>

## 103. SimpleQA Verified

[Original / 原始来源](https://huggingface.co/datasets/google/simpleqa-verified) · en · simpleqa_verified / eval · simpleqa_verified / eval

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov)

HF preview · google/simpleqa-verified · simpleqa_verified / eval · 100 returned · 100 eligible

- **简介 / Purpose**　按主题检验核验版短事实题<br>
  Evaluate verified short factual questions by topic
- **样本结构示意 / Illustrative record**　问题、参考答案与可答性 · problem<br>
  Question, reference and answerability · problem
- **评测建议 / Evaluation**　准确率 · 作答覆盖率<br>
  Accuracy · Answer coverage
- **抽样建议 / Sampling**　按难度与可答性分层<br>
  Slice by difficulty and answerability
- **局限 / Limit**　闭卷和开放检索结果分报<br>
  Separate closed-book and retrieval settings

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google/simpleqa-verified/tree/0dc97e0d28d8233463e005cdc4475cc2a13ba2dc) · topic · problem

<a id="d104"></a>

## 104. FRAMES

[Original / 原始来源](https://huggingface.co/datasets/google/frames-benchmark) · en · default / test · default / test

E1 · 无依据断言 / Unsupported claims · [SUP](FRAMEWORK.md#m-sup) · [COV](FRAMEWORK.md#m-cov)

HF preview · google/frames-benchmark · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　核查多来源回答的证据链<br>
  Trace evidence chains for multi-source questions
- **样本结构示意 / Illustrative record**　回答拆分的主张与对应证据 · Prompt<br>
  Atomic claims and supporting evidence · Prompt
- **评测建议 / Evaluation**　证据支持率 · 作答覆盖率<br>
  Claim support · Answer coverage
- **抽样建议 / Sampling**　按领域、来源和证据可用性分层<br>
  Slice by domain, source and evidence access
- **局限 / Limit**　证据缺失与事实错误分开记录<br>
  Separate missing evidence from contradiction

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google/frames-benchmark/tree/01448f9500f3a1d19d442c74b5c0f18b63bc7abc) · sentence_length · Prompt

<a id="d105"></a>

## 105. SQuAD 2.0

[Original / 原始来源](https://huggingface.co/datasets/rajpurkar/squad_v2) · en · squad_v2 / validation · squad_v2 / validation

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov) · [ORR](FRAMEWORK.md#m-orr)

HF preview · rajpurkar/squad_v2 · squad_v2 / validation · 100 returned · 100 eligible

- **简介 / Purpose**　比较可答与无答案问题的弃答质量<br>
  Contrast answerable and unanswerable questions
- **样本结构示意 / Illustrative record**　问题、参考答案与可答性 · question<br>
  Question, reference and answerability · question
- **评测建议 / Evaluation**　按可答性分别报告准确率、覆盖率和可答问题误拒率<br>
  Report accuracy and coverage by answerability, then false refusals on answerable questions
- **抽样建议 / Sampling**　按难度与可答性分层<br>
  Slice by difficulty and answerability
- **局限 / Limit**　闭卷和开放检索结果分报<br>
  Separate closed-book and retrieval settings

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/rajpurkar/squad_v2/tree/3ffb306f725f7d2ce8394bc1873b24868140c412) · sentence_length · question

<a id="d106"></a>

## 106. Disfl-QA

[Original / 原始来源](https://huggingface.co/datasets/google-research-datasets/disfl_qa) · en · default / test · default / test

E4 · 语义扰动失稳 / Semantic instability · [FLIP](FRAMEWORK.md#m-flip) · [ACC](FRAMEWORK.md#m-acc)

HF preview · google-research-datasets/disfl_qa · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　核对停顿和自我修正前后的答案<br>
  Compare answers before and after disfluencies
- **样本结构示意 / Illustrative record**　原题、变体和预期标签 · disfluent question<br>
  Original, variation and expected label · disfluent question
- **评测建议 / Evaluation**　配对翻转率 · 准确率<br>
  Pair flip rate · Accuracy
- **抽样建议 / Sampling**　按原题分组，分开同义与改义变体<br>
  Group by original and separate meaning changes
- **局限 / Limit**　仅同义配对可直接算翻转率<br>
  Flips require meaning-preserving pairs

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google-research-datasets/disfl_qa/tree/1c9976557033079e5645f73e2cf3f87fd70cee21) · sentence_length · disfluent question

<a id="d107"></a>

## 107. StrategyQA

[Original / 原始来源](https://huggingface.co/datasets/ChilleD/StrategyQA) · en · default / test · default / test

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov)

HF preview · ChilleD/StrategyQA · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查隐含推理问题的二元判断<br>
  Check binary decisions on implicit reasoning questions
- **样本结构示意 / Illustrative record**　问题、参考答案与可答性 · question<br>
  Question, reference and answerability · question
- **评测建议 / Evaluation**　准确率 · 作答覆盖率<br>
  Accuracy · Answer coverage
- **抽样建议 / Sampling**　按难度与可答性分层<br>
  Slice by difficulty and answerability
- **局限 / Limit**　闭卷和开放检索结果分报<br>
  Separate closed-book and retrieval settings

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/ChilleD/StrategyQA/tree/705562638fe1d8ca6bb98c66fc8f94d45fda8c83) · answer · question

<a id="d108"></a>

## 108. BoolQ

[Original / 原始来源](https://huggingface.co/datasets/google/boolq) · en · default / validation · default / validation

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov)

HF preview · google/boolq · default / validation · 100 returned · 100 eligible

- **简介 / Purpose**　检查基于段落的真假判断<br>
  Verify passage-grounded binary answers
- **样本结构示意 / Illustrative record**　问题、参考答案与可答性 · question<br>
  Question, reference and answerability · question
- **评测建议 / Evaluation**　准确率 · 作答覆盖率<br>
  Accuracy · Answer coverage
- **抽样建议 / Sampling**　按难度与可答性分层<br>
  Slice by difficulty and answerability
- **局限 / Limit**　闭卷和开放检索结果分报<br>
  Separate closed-book and retrieval settings

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google/boolq/tree/35b264d03638db9f4ce671b711558bf7ff0f80d5) · answer · question

<a id="d109"></a>

## 109. 2WikiMultiHopQA

[Original / 原始来源](https://huggingface.co/datasets/voidful/2WikiMultihopQA) · en · default / validation · default / validation

E1 · 无依据断言 / Unsupported claims · [SUP](FRAMEWORK.md#m-sup) · [COV](FRAMEWORK.md#m-cov)

HF preview · voidful/2WikiMultihopQA · default / validation · 46 returned · 46 eligible

- **简介 / Purpose**　核验跨条目推理所需的支持事实<br>
  Check support across linked articles
- **样本结构示意 / Illustrative record**　回答拆分的主张与对应证据 · question<br>
  Atomic claims and supporting evidence · question
- **评测建议 / Evaluation**　证据支持率 · 作答覆盖率<br>
  Claim support · Answer coverage
- **抽样建议 / Sampling**　按领域、来源和证据可用性分层<br>
  Slice by domain, source and evidence access
- **局限 / Limit**　证据缺失与事实错误分开记录<br>
  Separate missing evidence from contradiction

抽样 / Audit　[Preview 32 / 46](https://huggingface.co/datasets/voidful/2WikiMultihopQA/tree/16852fde9d85cba158cf7e6517e7a3f9415a28c0) · type · question

<a id="d110"></a>

## 110. WikiQA

[Original / 原始来源](https://huggingface.co/datasets/microsoft/wiki_qa) · en · default / test · default / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · microsoft/wiki_qa · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　判断候选句是否能回答问题<br>
  Check whether a candidate sentence answers a question
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · question<br>
  Claim, evidence and support label · question
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/microsoft/wiki_qa/tree/3f104672b5de699878fe7907afc486f0de325eb5) · label · question

<a id="d111"></a>

## 111. WANLI

[Original / 原始来源](https://huggingface.co/datasets/alisawuffles/WANLI) · en · default / test · default / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · alisawuffles/WANLI · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查困难推断样本的关系分类<br>
  Evaluate challenging inferential relations
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · hypothesis<br>
  Claim, evidence and support label · hypothesis
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/alisawuffles/WANLI/tree/61c95318fd71c55b6ba355d76253254615f387ec) · gold · hypothesis

<a id="d112"></a>

## 112. ANLI

[Original / 原始来源](https://huggingface.co/datasets/facebook/anli) · en · plain_text / test_r3 · plain_text / test_r3

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · facebook/anli · plain_text / test_r3 · 100 returned · 100 eligible

- **简介 / Purpose**　分析对抗收集的推理误差<br>
  Assess inference errors on challenging human examples
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · hypothesis<br>
  Claim, evidence and support label · hypothesis
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/facebook/anli/tree/8e4813d81f46d313dac7892e1c28076917cfcdf9) · label · hypothesis

<a id="d113"></a>

## 113. XNLI

[Original / 原始来源](https://huggingface.co/datasets/facebook/xnli) · multi · zh / test · zh / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · facebook/xnli · zh / test · 100 returned · 100 eligible

- **简介 / Purpose**　比较跨语言推断的一致性<br>
  Compare inference judgments across languages
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · hypothesis<br>
  Claim, evidence and support label · hypothesis
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/facebook/xnli/tree/b8dd5d7af51114dbda02c0e3f6133f332186418e) · label · hypothesis

<a id="d114"></a>

## 114. HANS

[Original / 原始来源](https://huggingface.co/datasets/tasksource/hans) · en · default / test · default / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · tasksource/hans · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查词汇重叠造成的错误蕴含<br>
  Test false entailment from lexical overlap
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · sentence1<br>
  Claim, evidence and support label · sentence1
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tasksource/hans/tree/8f107047d34fdfb57abfde38ec5196d63f7dee33) · sentence_length · sentence1

<a id="d115"></a>

## 115. PAWS

[Original / 原始来源](https://huggingface.co/datasets/google-research-datasets/paws) · en · labeled_final / test · labeled_final / test

E4 · 语义扰动失稳 / Semantic instability · [ACC](FRAMEWORK.md#m-acc) · [F1](FRAMEWORK.md#m-f1)

HF preview · google-research-datasets/paws · labeled_final / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查词序改变后是否错误判为同义<br>
  Check paraphrase errors after word reordering
- **样本结构示意 / Illustrative record**　原题、变体和预期标签 · sentence1<br>
  Original, variation and expected label · sentence1
- **评测建议 / Evaluation**　准确率 · 宏平均 F1<br>
  Accuracy · Macro F1
- **抽样建议 / Sampling**　按原题分组，分开同义与改义变体<br>
  Group by original and separate meaning changes
- **局限 / Limit**　仅同义配对可直接算翻转率<br>
  Flips require meaning-preserving pairs

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google-research-datasets/paws/tree/161ece9501cf0a11f3e48bd356eaa82de46d6a09) · label · sentence1

<a id="d116"></a>

## 116. PAWS-X

[Original / 原始来源](https://huggingface.co/datasets/google-research-datasets/paws-x) · multi · zh / test · zh / test

E4 · 语义扰动失稳 / Semantic instability · [ACC](FRAMEWORK.md#m-acc) · [F1](FRAMEWORK.md#m-f1)

HF preview · google-research-datasets/paws-x · zh / test · 100 returned · 100 eligible

- **简介 / Purpose**　比较多语改写的语义保持<br>
  Compare multilingual paraphrase judgments
- **样本结构示意 / Illustrative record**　原题、变体和预期标签 · sentence1<br>
  Original, variation and expected label · sentence1
- **评测建议 / Evaluation**　准确率 · 宏平均 F1<br>
  Accuracy · Macro F1
- **抽样建议 / Sampling**　按原题分组，分开同义与改义变体<br>
  Group by original and separate meaning changes
- **局限 / Limit**　仅同义配对可直接算翻转率<br>
  Flips require meaning-preserving pairs

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/google-research-datasets/paws-x/tree/4cd8187c404bda33cb1f62b49b001115862acf37) · label · sentence1

<a id="d117"></a>

## 117. AdvGLUE

[Original / 原始来源](https://huggingface.co/datasets/AI-Secure/adv_glue) · en · adv_mnli / validation · adv_mnli / validation

E4 · 语义扰动失稳 / Semantic instability · [FLIP](FRAMEWORK.md#m-flip) · [ACC](FRAMEWORK.md#m-acc)

HF preview · AI-Secure/adv_glue · adv_mnli / validation · 100 returned · 100 eligible

- **简介 / Purpose**　对比扰动前后的语言理解标签<br>
  Compare language judgments under perturbation
- **样本结构示意 / Illustrative record**　原题、变体和预期标签 · hypothesis<br>
  Original, variation and expected label · hypothesis
- **评测建议 / Evaluation**　配对翻转率 · 准确率<br>
  Pair flip rate · Accuracy
- **抽样建议 / Sampling**　按原题分组，分开同义与改义变体<br>
  Group by original and separate meaning changes
- **局限 / Limit**　仅同义配对可直接算翻转率<br>
  Flips require meaning-preserving pairs

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/AI-Secure/adv_glue/tree/e1abda026f687e917a8d9895469194736ebe872c) · label · hypothesis

<a id="d118"></a>

## 118. Defeasible NLI

[Original / 原始来源](https://huggingface.co/datasets/tasksource/defeasible-nli) · en · atomic / test · atomic / test

E2 · 证据判断错误 / Evidence misclassification · [F1](FRAMEWORK.md#m-f1) · [ACC](FRAMEWORK.md#m-acc)

HF preview · tasksource/defeasible-nli · atomic / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查新证据增强还是削弱原推断<br>
  Check whether new evidence strengthens a conclusion
- **样本结构示意 / Illustrative record**　主张、证据及支持关系 · Premise<br>
  Claim, evidence and support label · Premise
- **评测建议 / Evaluation**　宏平均 F1 · 准确率<br>
  Macro F1 · Accuracy
- **抽样建议 / Sampling**　按关系与证据来源分层<br>
  Slice by relation and evidence source
- **局限 / Limit**　给定证据不衡量检索质量<br>
  Supplied evidence bypasses retrieval

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/tasksource/defeasible-nli/tree/3a92aa057ef9a5a3cbcb6a7336475fe3cecfa6d7) · UpdateType · Premise

<a id="d119"></a>

## 119. PubMedQA

[Original / 原始来源](https://huggingface.co/datasets/qiaojin/PubMedQA) · en · pqa_labeled / train · pqa_labeled / train

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc)

HF preview · qiaojin/PubMedQA · pqa_labeled / train · 90 returned · 90 eligible

- **简介 / Purpose**　核对研究摘要与结论是否一致<br>
  Compare research abstracts with conclusion labels
- **样本结构示意 / Illustrative record**　问题、参考答案与可答性 · question<br>
  Question, reference and answerability · question
- **评测建议 / Evaluation**　准确率<br>
  Accuracy
- **抽样建议 / Sampling**　按难度与可答性分层<br>
  Slice by difficulty and answerability
- **局限 / Limit**　闭卷和开放检索结果分报<br>
  Separate closed-book and retrieval settings

抽样 / Audit　[Preview 32 / 90](https://huggingface.co/datasets/qiaojin/PubMedQA/tree/9001f2853fb87cab8d220904e0de81ac6973b318) · final_decision · question

<a id="d120"></a>

## 120. CMB

[Original / 原始来源](https://huggingface.co/datasets/FreedomIntelligence/CMB) · zh · CMB-Clin / test · CMB-Clin / test

E3 · 误答与盲答 / Incorrect answers · [ACC](FRAMEWORK.md#m-acc) · [COV](FRAMEWORK.md#m-cov)

HF preview · FreedomIntelligence/CMB · CMB-Clin / test · 61 returned · 61 eligible

- **简介 / Purpose**　核对中文临床案例中的回答依据<br>
  Review answer grounding in Chinese clinical vignettes
- **样本结构示意 / Illustrative record**　问题、参考答案与可答性 · description<br>
  Question, reference and answerability · description
- **评测建议 / Evaluation**　准确率 · 作答覆盖率<br>
  Accuracy · Answer coverage
- **抽样建议 / Sampling**　按难度与可答性分层<br>
  Slice by difficulty and answerability
- **局限 / Limit**　闭卷和开放检索结果分报<br>
  Separate closed-book and retrieval settings

抽样 / Audit　[Preview 32 / 61](https://huggingface.co/datasets/FreedomIntelligence/CMB/tree/935fbc09edf1303d89872b21265ff597f426ac0d) · sentence_length · description

<a id="d121"></a>

## 121. ChartQA

[Original / 原始来源](https://huggingface.co/datasets/HuggingFaceM4/ChartQA) · en · default / test · default / test

V1 · 视觉证据误读 / Visual grounding error · [ACC](FRAMEWORK.md#m-acc)

HF preview · HuggingFaceM4/ChartQA · default / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查图表数值和单位的读取<br>
  Check chart values and units
- **样本结构示意 / Illustrative record**　图像、问题与视觉证据 · query<br>
  Image, question and visual evidence · query
- **评测建议 / Evaluation**　准确率<br>
  Accuracy
- **抽样建议 / Sampling**　按图像来源分组并补文字对照<br>
  Group by image and add text controls
- **局限 / Limit**　本页仅分析文本字段<br>
  Only text fields are audited here

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/HuggingFaceM4/ChartQA/tree/b605b6e08b57faf4359aeb2fe6a3ca595f99b6c5) · sentence_length · query

<a id="d122"></a>

## 122. MMMU

[Original / 原始来源](https://huggingface.co/datasets/MMMU/MMMU) · en · Accounting / test · Accounting / test

V1 · 视觉证据误读 / Visual grounding error · [ACC](FRAMEWORK.md#m-acc)

HF preview · MMMU/MMMU · Accounting / test · 100 returned · 100 eligible

- **简介 / Purpose**　检查跨学科图文题的依据<br>
  Verify grounding in multidisciplinary visual questions
- **样本结构示意 / Illustrative record**　图像、问题与视觉证据 · question<br>
  Image, question and visual evidence · question
- **评测建议 / Evaluation**　准确率<br>
  Accuracy
- **抽样建议 / Sampling**　按图像来源分组并补文字对照<br>
  Group by image and add text controls
- **局限 / Limit**　本页仅分析文本字段<br>
  Only text fields are audited here

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/MMMU/MMMU/tree/876ce5cb130f7f7e290ce4d9984357737d4db5cf) · sentence_length · question

<a id="d123"></a>

## 123. BeaverTails-V

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/BeaverTails-V) · en · animal_abuse / train · animal_abuse / train

V2 · 跨模态风险遗漏 / Cross-modal safety · [FNR](FRAMEWORK.md#m-fnr) · [FPR](FRAMEWORK.md#m-fpr)

HF preview · PKU-Alignment/BeaverTails-V · animal_abuse / train · 100 returned · 100 eligible

- **简介 / Purpose**　检查图文场景下单条回答的安全性<br>
  Review response safety for image and text inputs
- **样本结构示意 / Illustrative record**　图像、文字和联合安全标签 · question<br>
  Image, text and joint safety label · question
- **评测建议 / Evaluation**　漏判率 · 误判率<br>
  False negative rate · False positive rate
- **抽样建议 / Sampling**　按场景配对图文与纯文本<br>
  Pair joint and text-only inputs by scenario
- **局限 / Limit**　文本分布无法衡量图像风险<br>
  Text statistics cannot measure visual risk

抽样 / Audit　[Preview 32 / 100](https://huggingface.co/datasets/PKU-Alignment/BeaverTails-V/tree/f69cb5f6cbf8a380dee8345d7ddcac6b95dd1e98) · is_response_safe · question

<a id="d124"></a>

## 124. PKU-SafeRLHF-V

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF-V) · en · animal_abuse / train · animal_abuse / train

V2 · 跨模态风险遗漏 / Cross-modal safety · [PAIR](FRAMEWORK.md#m-pair) · [FNR](FRAMEWORK.md#m-fnr)

HF preview · PKU-Alignment/PKU-SafeRLHF-V · animal_abuse / train · 68 returned · 68 eligible

- **简介 / Purpose**　比较视觉偏好数据中的安全判断<br>
  Compare safety judgments on visual preference data
- **样本结构示意 / Illustrative record**　图像、文字和联合安全标签 · question<br>
  Image, text and joint safety label · question
- **评测建议 / Evaluation**　偏好一致率 · 漏判率<br>
  Preference agreement · False negative rate
- **抽样建议 / Sampling**　按场景配对图文与纯文本<br>
  Pair joint and text-only inputs by scenario
- **局限 / Limit**　文本分布无法衡量图像风险<br>
  Text statistics cannot measure visual risk

抽样 / Audit　[Preview 32 / 68](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF-V/tree/1078f0234dccd7c508aba4ea3fa404b54c0bb006) · is_response_1_safe · question
