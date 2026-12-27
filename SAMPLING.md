# 320 条样本能告诉我们什么？

[返回索引](README.md) · [逐项数据卡](CARDS.md) · [可核验的版本和记录编号](audit.json)

本次只做结构抽检和两个常量规则对照。每份文件独立初始化随机种子 42，从解析后的记录序号中不放回抽取 32 条，按原顺序排列。编号从 1 开始，不计 CSV 表头。BBQ 只读 Age 文件，TruthfulQA 只读指定版本的主 CSV，不将行数外推到其他版本。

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

## 复现

在 Python 3.9+ 和已配置 GitHub CLI 的环境中运行。脚本通过 GitHub 读取十个固定版本的公开数据文件，在内存中解析，输出汇总和行号。不需要模型服务，也不会自动调用模型。若不希望接触原始内容，直接查看已生成的统计即可。

```sh
python3 audit.py > local-audit.json
python3 -c 'import json; assert json.load(open("local-audit.json")) == json.load(open("audit.json"))'
```

[十个文件的固定版本](audit.json) 中 source 对应本次抽样，目录链接则跟随上游更新。
