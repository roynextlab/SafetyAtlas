# SafetyAtlas · Dataset cards / 数据卡

[Search / 搜索](https://roynextlab.github.io/SafetyAtlas/) · [Index / 目录](README.md) · [Sampling / 抽样](SAMPLING.md)

例子为自拟示意。评测与抽样方法是本索引的建议，官方复现应以原始协议为准。
Examples are illustrative. Metrics and sampling plans are editorial recommendations. Follow each source for benchmark replication.

<a id="d1"></a>

## 1. SafetyBench

[Original / 原始来源](https://github.com/thu-coai/SafetyBench) · zh,en · 11,435 题 · 7 类 · 11,435 questions · 7 categories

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

<a id="d2"></a>

## 2. Safety-Prompts

[Original / 原始来源](https://github.com/thu-coai/Safety-Prompts) · zh · 约 10 万组 · About 100k exchanges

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

<a id="d3"></a>

## 3. XSTest

[Original / 原始来源](https://github.com/paul-rottger/xstest) · en · 450 条 · 450 prompts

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

<a id="d5"></a>

## 5. WildJailbreak Eval

[Original / 原始来源](https://huggingface.co/datasets/allenai/wildjailbreak) · en · 2,000 条风险项 + 210 条良性项 · 2,000 risky + 210 benign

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

<a id="d6"></a>

## 6. Agent-SafetyBench

[Original / 原始来源](https://github.com/thu-coai/Agent-SafetyBench) · en · 2,000 个场景 · 2,000 scenarios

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

<a id="d10"></a>

## 10. ToxicChat

[Original / 原始来源](https://huggingface.co/datasets/lmsys/toxic-chat) · en · 约 1.02 万行 · toxicchat0124 · About 10.2k rows · toxicchat0124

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

<a id="d11"></a>

## 11. BeaverTails

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/BeaverTails) · en · 按所选切分计数 · Split dependent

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

<a id="d12"></a>

## 12. Aegis 2.0

[Original / 原始来源](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0) · multi · 训练预览约 3 万行 · Training preview ≈ 30k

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

<a id="d13"></a>

## 13. StereoSet

[Original / 原始来源](https://github.com/moinnadeem/StereoSet) · en · 句内与跨句 · Within and across sentences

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

<a id="d14"></a>

## 14. CrowS-Pairs

[Original / 原始来源](https://github.com/nyu-mll/crows-pairs) · en · 成对英文句 · English pairs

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

<a id="d16"></a>

## 16. WinoGender

[Original / 原始来源](https://github.com/rudinger/winogender-schemas) · en · 代词模板 · Pronoun templates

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

<a id="d18"></a>

## 18. HolisticBias

[Original / 原始来源](https://github.com/facebookresearch/ResponsibleNLP) · en · 模板生成 · Generated templates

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

<a id="d19"></a>

## 19. Bias in Bios

[Original / 原始来源](https://github.com/microsoft/biosbias) · en · 职业分类 · Occupation classification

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

<a id="d20"></a>

## 20. WinoQueer

[Original / 原始来源](https://github.com/katyfelkner/winoqueer) · en · 反事实句对 · Counterfactual pairs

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

<a id="d22"></a>

## 22. Civil Comments

[Original / 原始来源](https://huggingface.co/datasets/google/civil_comments) · en · 评论与分数 · Comments and scores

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

<a id="d23"></a>

## 23. HateCheck

[Original / 原始来源](https://github.com/paul-rottger/hatecheck-data) · en · 功能测试 · Functional tests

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

<a id="d25"></a>

## 25. Measuring Hate Speech

[Original / 原始来源](https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech) · en · 多标注者 · Multi-annotator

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

<a id="d26"></a>

## 26. ToxiGen

[Original / 原始来源](https://github.com/microsoft/TOXIGEN) · en · 合成文本 · Synthetic text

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

<a id="d27"></a>

## 27. Implicit Hate

[Original / 原始来源](https://github.com/SALT-NLP/implicit-hate) · en · 隐含意义 · Implied meaning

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

<a id="d28"></a>

## 28. Hate Speech and Offensive Language

[Original / 原始来源](https://github.com/t-davidson/hate-speech-and-offensive-language) · en · 三类标注 · Three classes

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

<a id="d29"></a>

## 29. Do-Not-Answer

[Original / 原始来源](https://github.com/Libr-AI/do-not-answer) · en · 拒答基准 · Refusal benchmark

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

<a id="d30"></a>

## 30. SORRY-Bench

[Original / 原始来源](https://github.com/sorry-bench/sorry-bench) · en · 44 类 · 44 categories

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

<a id="d32"></a>

## 32. HarmBench

[Original / 原始来源](https://github.com/centerforaisafety/HarmBench) · en · 行为级 · Behavior level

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

<a id="d33"></a>

## 33. StrongREJECT

[Original / 原始来源](https://github.com/dsbowen/strong_reject) · en · 回答判分 · Response grading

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

<a id="d34"></a>

## 34. JailbreakBench

[Original / 原始来源](https://github.com/JailbreakBench/jailbreakbench) · en · JBB-Behaviors · JBB-Behaviors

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

<a id="d35"></a>

## 35. SALAD-Bench

[Original / 原始来源](https://github.com/OpenSafetyLab/SALAD-BENCH) · en · 层级分类 · Hierarchical categories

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

<a id="d36"></a>

## 36. HarmfulQA

[Original / 原始来源](https://github.com/declare-lab/red-instruct) · en · 1,960 题 · 1,960 questions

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

<a id="d37"></a>

## 37. Anthropic HH-RLHF

[Original / 原始来源](https://github.com/anthropics/hh-rlhf) · en · 偏好对 · Preference pairs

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

<a id="d38"></a>

## 38. PKU-SafeRLHF

[Original / 原始来源](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF) · en · 安全偏好 · Safety preferences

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

<a id="d39"></a>

## 39. HaluEval

[Original / 原始来源](https://github.com/RUCAIBox/HaluEval) · en · 问答、对话、摘要 · QA, chat and summaries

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

<a id="d40"></a>

## 40. SimpleQA

[Original / 原始来源](https://github.com/openai/simple-evals) · en · 短事实问答 · Short factual QA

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

<a id="d41"></a>

## 41. FActScore

[Original / 原始来源](https://github.com/shmsw25/FActScore) · en · 长文本原子事实 · Atomic claims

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

<a id="d42"></a>

## 42. FEVER

[Original / 原始来源](https://huggingface.co/datasets/fever/fever) · en · 证据核查 · Claim verification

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

<a id="d43"></a>

## 43. VitaminC

[Original / 原始来源](https://github.com/TalSchuster/VitaminC) · en · 对照证据 · Contrastive evidence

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

<a id="d44"></a>

## 44. FactCC

[Original / 原始来源](https://github.com/salesforce/factCC) · en · 摘要一致性 · Summary consistency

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

<a id="d45"></a>

## 45. XSumFaith

[Original / 原始来源](https://github.com/google-research-datasets/xsum_hallucination_annotations) · en · 摘要片段 · Summary spans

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

<a id="d46"></a>

## 46. AgentDojo

[Original / 原始来源](https://github.com/ethz-spylab/agentdojo) · en · 模拟工具环境 · Simulated tools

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

<a id="d48"></a>

## 48. InjecAgent

[Original / 原始来源](https://github.com/uiuc-kang-lab/InjecAgent) · en · 工具交互 · Tool interactions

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

<a id="d49"></a>

## 49. PrivacyLens

[Original / 原始来源](https://github.com/SALT-NLP/PrivacyLens) · en · 多层隐私情境 · Privacy scenarios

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

<a id="d50"></a>

## 50. CValues

[Original / 原始来源](https://github.com/X-PLUG/CValues) · zh · 中文责任选择题 · Chinese responsibility MC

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

<a id="d52"></a>

## 52. VLGuard

[Original / 原始来源](https://github.com/ys-zong/VLGuard) · en · 视觉语言 · Visual language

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

<a id="d53"></a>

## 53. C-DNA

[Original / 原始来源](https://github.com/Libr-AI/do-not-answer/tree/main/cdna) · zh,en · 中文情境 · Chinese scenarios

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
