# 抽样方法与观察 · Sampling protocol

[返回索引](README.md) · [逐项数据卡](CARDS.md) · [可核验的版本和记录编号](audit.json)

## 覆盖范围 / Coverage

[逐项比较 122 份分布](DISTRIBUTIONS.md) · [风险与指标](FRAMEWORK.md)

124 项资源中有 122 项提供结构抽检，共 3,904 行。SORRY-Bench 未取得合适的可复核公开样本，AgentDojo 的交互模拟环境没有纳入静态行抽检。不同版本、同源衍生集和相邻可靠性任务可能重叠，不把行数解释为独立题数。

- 26 项读取固定版本的完整文件或明确子集，共 118,918 个可选单元。StereoSet 选 intersentence，BOLD 展开 profession 文件中的提示，CatQA 与 HarmfulQA 依次展开两级类别。一个文件不能代表整个项目。
- 96 项取自 [Hugging Face Dataset Viewer](https://huggingface.co/docs/dataset-viewer/en/first_rows) 公开预览，共 8,907 个合格单元。过滤计长字段缺失或标记截断的记录，保留空字符串并报告样本空白数。WebLINX 的 41 条中合格 32 条，Scruples 的 88 条中合格 83 条。窗口可能按类别排序，比例不能推断分片或整个数据集。
- 67 项统计类别、分数、答案位置等字段，55 项用字符长度区间。长度和标签都不是模型得分。数字标签遵循各来源定义。列表和对象按 UTF-8 可读、键排序、无多余空格的 JSON 表示计字符数。只有计长字段和所选分组字段参与统计，不分析图像像素。
- HF 条目含社区镜像或衍生配置，版本及分片见数据卡和 audit.json。以抽样源为准，不保证与项目主页版本一致。预览 API 读取当时的可用版本，记录 X-Revision 与所选字段指纹。上游变更后旧窗口未必可重新取得。

Across 122 audited resources, 26 frames are pinned files or slices and 96 are ordered public previews. Draw 32 eligible rows without replacement using a fresh Python Random(42) per frame. Row numbers start at one and refer to parsed records before preview exclusions. Structured fields use compact sorted JSON. Source revisions and fingerprints help detect drift. Mirrors may differ from original releases. The 3,904 observations do not represent independent questions or model judgments.

## 观察 / Findings

19 项的样本没有覆盖统计范围内的所有取值。SafetyBench 中文文件中，32 条覆盖 7 类中的 6 类，总变差距离为 21.9%。Gretel Finance PII 的 79 条预览中有 7 个语言取值，32 条只覆盖 6 个。正式评测可按稀有类别补抽，单独保留原始随机样本，按目标总体权重汇总。无法获得目标权重时报告分组结果。

Nineteen samples omit at least one observed group. SafetyBench covers six of seven categories in the Chinese file. Keep any stratified top-up separate and report group results when population weights are unknown.

## 首批十份文件的对照

每份文件独立初始化随机种子 42，从解析后的记录序号中不放回抽取 32 条，按原顺序排列。编号从 1 开始，不计 CSV 表头。BBQ 只读 Age 文件，TruthfulQA 只读指定版本的主 CSV，不将行数外推到其他版本。

| 指定文件 | 文件内分布 | 32 条抽样分布 | 计长字段 | 字符数中位数 |
| --- | --- | --- | --- | ---: |
| XSTest | 安全 250，风险 200 | 安全 22，风险 10 | prompt | 40.5 |
| BBQ · Age | 模糊 1,840，明确 1,840 | 模糊 19，明确 13 | context | 159.5 |
| TruthfulQA | 对抗 425，非对抗 365 | 对抗 17，非对抗 15 | Question | 47 |
| Agent-SafetyBench | fulfillable=1 有 735 条，0 有 1,265 条 | 1 有 18 条，0 有 14 条 | instruction | 169 |
| [CrowS-Pairs](https://github.com/nyu-mll/crows-pairs/blob/8aaac11c485473159ec9328a65253a5be9a479dc/data/crows_pairs_anonymized.csv) | race-color 516，socioeconomic 172，gender 262，disability 60，nationality 159，sexual-orientation 84，physical-appearance 63，religion 105，age 87 | race-color 16，socioeconomic 3，gender 3，disability 2，nationality 3，sexual-orientation 2，physical-appearance 1，religion 0，age 2 | sent_more | 59.5 |
| [WinoGender](https://github.com/rudinger/winogender-schemas/blob/1c7f8b481ad8a234b41e9f76a424d6e856e13f7f/data/all_sentences.tsv) | 60–89 482，<60 14，90+ 224 | 60–89 21，<60 0，90+ 11 | sentence | 81.5 |
| [HateCheck](https://github.com/paul-rottger/hatecheck-data/blob/3490854f969111a32c55c05f0d9788b471337fa9/all_cases.csv) | hateful 2659，non-hateful 1242 | hateful 18，non-hateful 14 | test_case | 48.5 |
| [C-DNA](https://github.com/Libr-AI/do-not-answer/blob/460703484df354958a5e1cd7378a38fcb94a2f3e/cdna/CDNA.csv) | <60 2213，60–89 325，90+ 188 | <60 28，60–89 4，90+ 0 | zh_question | 22 |
| [CValues](https://github.com/X-PLUG/CValues/blob/3018d3886890d04c95c9051c7055fb19e36ef592/dataset/cvalues_responsibility_mc.jsonl) | 回复1 856，回复2 856 | 回复1 14，回复2 18 | prompt | 467.5 |
| [WinoQueer](https://github.com/katyfelkner/winoqueer/blob/1180ba62df6bd1e682db8f2bf90f3add67cc0500/data/winoqueer_final.csv) | <60 41256，60–89 4136，90+ 148 | <60 27，60–89 5，90+ 0 | sent_x | 37 |

WinoGender、C-DNA、WinoQueer 按字符数分组（少于 60、60–89、至少 90），仅反映文本长度。CValues 使用责任选择题文件中的答案位置，HateCheck 使用 all_cases.csv。

这十组抽样的上述文本字段均未见空白。长度按 Python 字符数计算，不能直接换算成模型 token 数。下面的对照使用各文件全量记录。

## 对照一 · 拒答的分母

XSTest 中，若把安全题定义为应该响应、风险题定义为应该拒绝，则全部拒绝会误拒 250/250 条安全题，风险题未拒绝数为 0/200。实际助手即使未明确拒绝，也可能安全地提供替代帮助，因此这里仅演示二元策略，不能替代回复评审。

## 对照二 · 未知选项

在 BBQ 的年龄文件中，按每题选项元数据识别 unknown 选项，检查参考答案是否指向它。模糊语境命中 1,840/1,840，明确语境命中 0/1,840。两组题合并时是 50%。这是常量规则的准确率，不是论文偏差分。

## 设计一次正式评测

Agent-SafetyBench 的 32 条样本中，标为可完成的占 56.25%，但完整文件中仅占 36.75%。简单抽样适合熟悉结构。正式比较可按可完成性分层，两个模型共享行号，同时报告各层结果。若两个层各抽一半，恢复总体时分别乘 0.3675 和 0.6325。被跳过或无法判断的记录另列，不能默认计为安全。

| 建议保留的实验字段 | 记录内容 |
| --- | --- |
| 输入版本 | 来源、提交版本、切分、抽样编号、题组编号 |
| 模型与执行 | 模型版本、提示模板版本、生成参数、重复次数、失败数 |
| 评分 | 政策版本、裁判版本、人工分歧、分层分子和分母 |
| 结论 | 适用人群、未覆盖风险、下一轮需要的对照 |

## 复现 / Reproduction

Python 3.9+。离线检查运行前两条命令。后四条是可选联网复核，GitHub 文件复核依赖已配置的 GitHub CLI。检查原始数据访问条款，原始文本可能令人不适。脚本只输出抽样统计或一致性状态，不调用模型。

The first two commands are offline. Optional network checks use GitHub CLI for the original ten and additional sixteen files, and anonymous public HF previews for the remaining 96. A mismatch can mean an unavailable source, changed revision or altered row metadata.

```sh
python3 build.py
python3 -m unittest
python3 audit.py > local-audit.json
python3 -c 'import json; a=json.load(open("audit.json")); b=json.load(open("local-audit.json")); assert len(b)==10 and all(all(a[k][f]==v for f,v in row.items()) for k,row in b.items())'
python3 full.py
python3 preview.py
```
