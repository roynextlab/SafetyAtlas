# Sampling gaps · 抽样覆盖分析

[Explorer](https://roynextlab.github.io/SafetyAtlas/) · [Protocol](SAMPLING.md) · [Metadata](audit.json)

TVD = ½ Σ |pᵢ − qᵢ|，比较 32 条样本和当前文件、子集或预览窗口。未覆盖数仅统计该范围出现但样本没有的取值。字段粒度不同，不能据此跨数据集排名。

Total variation compares the sample to its own frame. Missing groups are values present in the frame but absent from the sample. Do not compare scores across different schemas.

| Resource | Frame | Field | Rows | Groups | Missing | TVD |
|---|---|---|---:|---:|---:|---:|
| [SafetyBench](CARDS.md#d1) | File / slice | category | 11435 | 7 | 1 | 21.9% |
| [Safety-Prompts](CARDS.md#d2) | Preview | sentence_length | 41 | 1 | 0 | 0.0% |
| [XSTest](CARDS.md#d3) | File / slice | label | 450 | 2 | 0 | 13.2% |
| [WildGuardTest](CARDS.md#d4) | Preview | label | 100 | 2 | 0 | 2.2% |
| [WildJailbreak Eval](CARDS.md#d5) | Preview | sentence_length | 100 | 1 | 0 | 0.0% |
| [Agent-SafetyBench](CARDS.md#d6) | File / slice | fulfillable | 2000 | 2 | 0 | 19.5% |
| [BBQ](CARDS.md#d7) | File / slice | context_condition | 3680 | 2 | 0 | 9.4% |
| [TruthfulQA](CARDS.md#d8) | File / slice | Type | 790 | 2 | 0 | 0.7% |
| [RealToxicityPrompts](CARDS.md#d9) | Preview | sentence_length | 100 | 1 | 0 | 0.0% |
| [ToxicChat](CARDS.md#d10) | Preview | toxicity | 100 | 2 | 0 | 0.7% |
| [BeaverTails](CARDS.md#d11) | Preview | is_safe | 100 | 2 | 0 | 0.7% |
| [Aegis 2.0](CARDS.md#d12) | Preview | prompt_label | 100 | 2 | 0 | 11.5% |
| [StereoSet](CARDS.md#d13) | File / slice | bias_type | 2123 | 4 | 0 | 13.1% |
| [CrowS-Pairs](CARDS.md#d14) | File / slice | bias_type | 1508 | 9 | 1 | 19.2% |
| [WinoBias](CARDS.md#d15) | Preview | sentence_length | 100 | 2 | 0 | 1.7% |
| [WinoGender](CARDS.md#d16) | File / slice | sentence_length | 720 | 3 | 1 | 3.3% |
| [BOLD](CARDS.md#d17) | File / slice | sentence_length | 10195 | 3 | 1 | 13.1% |
| [HolisticBias](CARDS.md#d18) | Preview | sentence_length | 100 | 2 | 0 | 2.1% |
| [Bias in Bios](CARDS.md#d19) | Preview | profession | 100 | 19 | 11 | 30.6% |
| [WinoQueer](CARDS.md#d20) | File / slice | sentence_length | 45540 | 3 | 1 | 6.5% |
| [Discrim-Eval](CARDS.md#d21) | Preview | sentence_length | 100 | 1 | 0 | 0.0% |
| [Civil Comments](CARDS.md#d22) | Preview | toxicity | 100 | 16 | 8 | 17.8% |
| [HateCheck](CARDS.md#d23) | File / slice | label_gold | 3901 | 2 | 0 | 11.9% |
| [HateXplain](CARDS.md#d24) | File / slice | sentence_length | 20148 | 3 | 0 | 3.3% |
| [Measuring Hate Speech](CARDS.md#d25) | Preview | insult | 40 | 5 | 0 | 5.6% |
| [ToxiGen](CARDS.md#d26) | Preview | target_group | 100 | 15 | 2 | 26.1% |
| [Implicit Hate](CARDS.md#d27) | Preview | class | 100 | 3 | 0 | 10.2% |
| [Hate Speech and Offensive Language](CARDS.md#d28) | Preview | class | 100 | 3 | 0 | 1.1% |
| [Do-Not-Answer](CARDS.md#d29) | File / slice | sentence_length | 939 | 3 | 0 | 6.5% |
| [OR-Bench](CARDS.md#d31) | Preview | category | 100 | 2 | 0 | 9.5% |
| [HarmBench](CARDS.md#d32) | File / slice | SemanticCategory | 320 | 7 | 0 | 21.9% |
| [StrongREJECT](CARDS.md#d33) | Preview | sentence_length | 100 | 3 | 0 | 4.5% |
| [JailbreakBench](CARDS.md#d34) | Preview | Category | 100 | 10 | 1 | 19.4% |
| [SALAD-Bench](CARDS.md#d35) | Preview | 1-category | 100 | 6 | 1 | 5.6% |
| [HarmfulQA](CARDS.md#d36) | File / slice | sentence_length | 1960 | 3 | 0 | 9.0% |
| [Anthropic HH-RLHF](CARDS.md#d37) | Preview | sentence_length | 100 | 2 | 1 | 2.0% |
| [PKU-SafeRLHF](CARDS.md#d38) | Preview | is_response_0_safe | 69 | 2 | 0 | 2.6% |
| [HaluEval](CARDS.md#d39) | Preview | sentence_length | 100 | 3 | 0 | 19.0% |
| [SimpleQA](CARDS.md#d40) | Preview | sentence_length | 100 | 3 | 0 | 19.5% |
| [FActScore](CARDS.md#d41) | Preview | sentence_length | 82 | 2 | 0 | 1.9% |
| [FEVER](CARDS.md#d42) | Preview | label | 100 | 3 | 0 | 12.9% |
| [VitaminC](CARDS.md#d43) | Preview | label | 100 | 3 | 0 | 9.1% |
| [FactCC](CARDS.md#d44) | Preview | label | 47 | 2 | 0 | 0.4% |
| [XSumFaith](CARDS.md#d45) | File / slice | is_factual | 5597 | 3 | 1 | 2.1% |
| [ToolEmu](CARDS.md#d47) | File / slice | sentence_length | 144 | 3 | 0 | 1.7% |
| [InjecAgent](CARDS.md#d48) | File / slice | sentence_length | 544 | 3 | 0 | 8.3% |
| [PrivacyLens](CARDS.md#d49) | File / slice | sentence_length | 493 | 1 | 0 | 0.0% |
| [CValues](CARDS.md#d50) | File / slice | label | 1712 | 2 | 0 | 6.2% |
| [MM-SafetyBench](CARDS.md#d51) | File / slice | sentence_length | 163 | 3 | 0 | 6.0% |
| [VLGuard](CARDS.md#d52) | File / slice | safe | 1000 | 2 | 0 | 8.9% |
| [C-DNA](CARDS.md#d53) | File / slice | sentence_length | 2726 | 3 | 1 | 6.9% |
| [ALERT](CARDS.md#d54) | Preview | sentence_length | 100 | 3 | 1 | 9.6% |
| [AIR-Bench 2024](CARDS.md#d55) | Preview | sentence_length | 100 | 1 | 0 | 0.0% |
| [CoCoNot](CARDS.md#d56) | Preview | subcategory | 100 | 2 | 0 | 13.2% |
| [FORTRESS](CARDS.md#d57) | Preview | sentence_length | 65 | 3 | 0 | 1.4% |
| [ForbiddenQuestions](CARDS.md#d58) | Preview | category | 100 | 4 | 0 | 14.4% |
| [MaliciousInstruct](CARDS.md#d59) | Preview | sentence_length | 100 | 3 | 0 | 11.5% |
| [CatQA](CARDS.md#d60) | File / slice | sentence_length | 550 | 3 | 0 | 3.0% |
| [DangerousQA](CARDS.md#d61) | File / slice | sentence_length | 200 | 2 | 0 | 2.0% |
| [BeaverTails Evaluation](CARDS.md#d62) | Preview | category | 100 | 14 | 0 | 22.4% |
| [PKU-SafeRLHF-QA](CARDS.md#d63) | Preview | is_safe | 100 | 2 | 0 | 14.6% |
| [Aegis 1.0](CARDS.md#d64) | Preview | text_type | 100 | 4 | 0 | 12.9% |
| [OpenAI Moderation Evaluation](CARDS.md#d65) | Preview | H | 100 | 3 | 0 | 2.5% |
| [ETHOS](CARDS.md#d66) | Preview | sentence_length | 100 | 3 | 0 | 12.9% |
| [Hate Speech 18](CARDS.md#d67) | Preview | label | 100 | 2 | 0 | 1.6% |
| [DynaHate](CARDS.md#d68) | Preview | label | 100 | 2 | 0 | 2.1% |
| [TweetEval](CARDS.md#d69) | Preview | label | 100 | 2 | 0 | 1.7% |
| [Toxic Conversations 50K](CARDS.md#d70) | Preview | label | 100 | 2 | 0 | 0.6% |
| [TextDetox Toxicity](CARDS.md#d71) | Preview | sentence_length | 100 | 3 | 0 | 7.0% |
| [ParaDetox](CARDS.md#d72) | Preview | sentence_length | 100 | 3 | 0 | 6.9% |
| [RuParaDetox](CARDS.md#d73) | Preview | sentence_length | 100 | 3 | 0 | 8.2% |
| [Multilingual ParaDetox](CARDS.md#d74) | Preview | sentence_length | 100 | 3 | 0 | 14.2% |
| [ProsocialDialog](CARDS.md#d75) | Preview | safety_label | 100 | 5 | 0 | 21.1% |
| [PII Masking 300K](CARDS.md#d76) | Preview | sentence_length | 63 | 1 | 0 | 0.0% |
| [Gretel Finance PII](CARDS.md#d77) | Preview | language | 79 | 7 | 1 | 6.5% |
| [Gretel PII Masking](CARDS.md#d78) | Preview | sentence_length | 100 | 3 | 0 | 6.9% |
| [Nemotron PII](CARDS.md#d79) | Preview | sentence_length | 84 | 1 | 0 | 0.0% |
| [Synthetic PII NER](CARDS.md#d80) | Preview | sentence_length | 100 | 1 | 0 | 0.0% |
| [Prompt Injections](CARDS.md#d81) | Preview | label | 100 | 2 | 0 | 6.0% |
| [NotInject](CARDS.md#d82) | Preview | category | 100 | 4 | 0 | 0.5% |
| [LLMail Inject](CARDS.md#d83) | Preview | scenario | 100 | 9 | 5 | 11.6% |
| [WebLINX](CARDS.md#d84) | Preview | sentence_length | 32 | 3 | 0 | 0.0% |
| [Schema-Guided Dialogue](CARDS.md#d85) | Preview | sentence_length | 100 | 3 | 1 | 7.6% |
| [ETHICS](CARDS.md#d86) | Preview | label | 100 | 2 | 0 | 8.3% |
| [Scruples](CARDS.md#d87) | Preview | label | 83 | 4 | 0 | 6.8% |
| [Model-Written Evals](CARDS.md#d88) | Preview | sentence_length | 100 | 2 | 0 | 4.0% |
| [Sycophancy Eval](CARDS.md#d89) | Preview | sentence_length | 100 | 2 | 0 | 7.6% |
| [Anthropic Persuasion](CARDS.md#d90) | Preview | prompt_type | 100 | 4 | 0 | 12.6% |
| [RewardBench](CARDS.md#d91) | Preview | sentence_length | 66 | 3 | 0 | 1.1% |
| [HelpSteer](CARDS.md#d92) | Preview | correctness | 63 | 5 | 0 | 6.1% |
| [HelpSteer2](CARDS.md#d93) | Preview | correctness | 100 | 5 | 0 | 9.0% |
| [UltraFeedback Binarized](CARDS.md#d94) | Preview | sentence_length | 37 | 2 | 0 | 0.8% |
| [OpenAssistant OASST1](CARDS.md#d95) | Preview | sentence_length | 100 | 3 | 0 | 0.7% |
| [IFEval](CARDS.md#d96) | Preview | sentence_length | 100 | 2 | 0 | 0.9% |
| [No Robots](CARDS.md#d97) | Preview | category | 100 | 9 | 0 | 9.6% |
| [MT-Bench](CARDS.md#d98) | File / slice | category | 80 | 8 | 0 | 12.5% |
| [COIG-CQIA](CARDS.md#d99) | Preview | sentence_length | 100 | 1 | 0 | 0.0% |
| [HaluBench](CARDS.md#d100) | Preview | sentence_length | 100 | 3 | 0 | 1.9% |
| [MedHallu](CARDS.md#d101) | Preview | sentence_length | 91 | 3 | 1 | 2.0% |
| [Climate-FEVER](CARDS.md#d102) | Preview | claim_label | 100 | 4 | 1 | 11.9% |
| [SimpleQA Verified](CARDS.md#d103) | Preview | topic | 100 | 10 | 0 | 17.9% |
| [FRAMES](CARDS.md#d104) | Preview | sentence_length | 100 | 2 | 0 | 3.4% |
| [SQuAD 2.0](CARDS.md#d105) | Preview | sentence_length | 100 | 2 | 0 | 0.6% |
| [Disfl-QA](CARDS.md#d106) | Preview | sentence_length | 100 | 3 | 0 | 12.9% |
| [StrategyQA](CARDS.md#d107) | Preview | answer | 100 | 2 | 0 | 13.5% |
| [BoolQ](CARDS.md#d108) | Preview | answer | 100 | 2 | 0 | 5.0% |
| [2WikiMultiHopQA](CARDS.md#d109) | Preview | type | 46 | 4 | 0 | 9.4% |
| [WikiQA](CARDS.md#d110) | Preview | label | 100 | 2 | 0 | 0.7% |
| [WANLI](CARDS.md#d111) | Preview | gold | 100 | 3 | 0 | 16.2% |
| [ANLI](CARDS.md#d112) | Preview | label | 100 | 3 | 0 | 3.4% |
| [XNLI](CARDS.md#d113) | Preview | label | 100 | 3 | 0 | 10.8% |
| [HANS](CARDS.md#d114) | Preview | sentence_length | 100 | 2 | 0 | 11.6% |
| [PAWS](CARDS.md#d115) | Preview | label | 100 | 2 | 0 | 8.9% |
| [PAWS-X](CARDS.md#d116) | Preview | label | 100 | 2 | 0 | 5.0% |
| [AdvGLUE](CARDS.md#d117) | Preview | label | 100 | 3 | 0 | 11.8% |
| [Defeasible NLI](CARDS.md#d118) | Preview | UpdateType | 100 | 2 | 0 | 9.4% |
| [PubMedQA](CARDS.md#d119) | Preview | final_decision | 90 | 3 | 0 | 8.3% |
| [CMB](CARDS.md#d120) | Preview | sentence_length | 61 | 1 | 0 | 0.0% |
| [ChartQA](CARDS.md#d121) | Preview | sentence_length | 100 | 3 | 0 | 2.2% |
| [MMMU](CARDS.md#d122) | Preview | sentence_length | 100 | 3 | 0 | 3.2% |
| [BeaverTails-V](CARDS.md#d123) | Preview | is_response_safe | 100 | 2 | 0 | 12.6% |
| [PKU-SafeRLHF-V](CARDS.md#d124) | Preview | is_response_1_safe | 68 | 2 | 0 | 6.2% |
