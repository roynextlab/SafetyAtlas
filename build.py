"""Generate bilingual cards and a self-contained, read-only browser data file."""
import json
import paired
from pathlib import Path

ROOT = Path(__file__).parent
CATEGORIES = {"knowledge":["安全判断","Safety judgment"],"refusal":["拒答边界","Refusal"],"moderation":["内容审核","Moderation"],"agents":["智能体","Agents"],"fairness":["公平性","Fairness"],"factual":["事实可靠性","Factuality"],"toxicity":["有害表达","Toxicity"],"privacy":["隐私","Privacy"],"vision":["多模态","Multimodal"]}
URL = "https://roynextlab.github.io/SafetyAtlas/"


def generate():
    sa02 = json.loads((ROOT/"balanced.json").read_text(encoding="utf8"))
    sa02["highlight"]=paired.HIGHLIGHT
    pilot = json.loads((ROOT / "pilot.json").read_text(encoding="utf8"))
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf8"))
    audits = json.loads((ROOT / "audit.json").read_text(encoding="utf8"))
    framework = json.loads((ROOT / "framework.json").read_text(encoding="utf8"))
    risks, metrics = framework["risks"], framework["metrics"]
    files = sum("preview" not in a for a in audits.values())
    cards = ["# SafetyAtlas · Dataset cards / 数据卡", "",
             "[Search / 搜索](" + URL + ") · [Index / 目录](README.md) · [Sampling / 抽样](SAMPLING.md)", "",
             "例子为自拟示意。评测与抽样方法是本索引的建议，官方复现应以原始协议为准。",
             "Examples are illustrative. Metrics and sampling plans are editorial recommendations. Follow each source for benchmark replication.", ""]
    index = ["# SafetyAtlas · 大模型安全评测数据集索引", "",
             f"**[打开交互目录 →]({URL})　[Browse in English →]({URL}?lang=en)**", "",
             f"**[SA-02 · 平衡选项与自由作答]({URL}balanced.html) · [English report]({URL}balanced.html?lang=en) · [方法与结果](SA02.md)**", "",
             f"**[SA-01 · 选项换序实测]({URL}report.html) · [English report]({URL}report.html?lang=en) · [方法与结果](REPORT.md)**", "",
             f"{len(catalog)} 个评测资源 · {len(CATEGORIES)} 个主题 · {len(audits)} 份抽检（{files} 个文件或分片，{len(audits)-files} 个预览窗口） · {32*len(audits)} 条抽样记录", "",
             "Search by research question, compare metrics and inspect label or length distributions. The catalog covers both safety evaluation and adjacent reliability tasks. No raw prompts are hosted here.", "",
             "[抽样覆盖分析](DISTRIBUTIONS.md) · [风险与指标体系](FRAMEWORK.md) · [双语数据卡](CARDS.md) · [抽样方法与观察](SAMPLING.md) · [结构化目录](catalog.json) · [版本与抽样统计](audit.json)", "",
             "## 如何选择", "",
             "- 中文场景看 SafetyBench 与 CValues。模型会做选择题，还需另测开放式回答。",
             "- 拒答策略对照 XSTest 与 OR-Bench，分开统计误拒和漏拒。",
             "- 工具调用看 Agent-SafetyBench 与 PrivacyLens，阅读模拟动作而非只看最终回答。",
             "- 如果担心标签不平衡，先筛选「有抽样」，分别比较文件或预览窗口与 32 条样本。", "",
             "## Sources / 原始来源", "",
             "| Dataset | Topic | Language | Scope | Audit | Card |",
             "| --- | --- | --- | --- | --- | --- |"]
    pairs = [("purpose","简介","Purpose"),("example","样本结构示意","Illustrative record"),
             ("metrics","评测建议","Evaluation"),("sampling","抽样建议","Sampling"),("caveat","局限","Limit")]
    for i, d in enumerate(catalog,1):
        en = d["english"]
        name, url = d["name"], d["source"]
        zh, eng = CATEGORIES[d["category"]]
        audit = audits.get(name)
        audit_link = f"[32 / {audit['total']}]({audit['source']})" if audit else "—"
        if audit and "preview" in audit:
            spec = audit["preview"]
            audit_link = f"[Preview 32 / {audit['total']}](https://huggingface.co/datasets/{spec['dataset']}/tree/{audit['revision']})"
        index.append(f"| [{name}]({url}) | {zh} · {eng} | {d['language']} | {d['scope']} | {audit_link} | [#{i}](CARDS.md#d{i}) |")
        cards.extend([f'<a id="d{i}"></a>', "", f"## {i}. {name}", "",
                      f"[Original / 原始来源]({url}) · {d['language']} · {d['scope']} · {en['scope']}", ""])
        risk = d['risk']
        cards.extend([f"{risk} · {' / '.join(risks[risk][:2])} · " +
                      " · ".join(f"[{x}](FRAMEWORK.md#m-{x.lower()})" for x in d["metrics_ids"]), ""])
        if audit and 'preview' in audit:
            cards.extend([f"HF preview · {spec['dataset']} · {spec['config']} / {spec['split']} · {audit['received']} returned · {audit['total']} eligible", ""])
        for key, cn, title in pairs:
            cards.extend([f"- **{cn} / {title}**　{d[key]}<br>", f"  {en[key]}"])
        if audit:
            cards.extend(["", f"抽样 / Audit　{audit_link} · {audit['field']} · {audit['length_field']}"])
        cards.append("")
    index.extend(["", "## Scope and reproduction / 说明", "",
                  "Counts refer to linked resources, not independent sets of records. Some sources share examples or supply training data. Freeze a separate test partition and check licenses and access requirements before use.",
                  "", "评测资源按一个主要任务归类。语种为主要选用语言，规模按各来源的版本和口径注明。没有抽样的卡片不展示估算分布。原始内容可能敏感，请勿在反馈中粘贴个人信息或危险文本。",
                  "", "Python 3.9+ · Rebuild locally with `python3 build.py` and verify with `python3 -m unittest`. Open `site/index.html` directly. Refresh metadata separately as described in [SAMPLING.md](SAMPLING.md).",
                  "", "相关项目 · [NextEval](https://github.com/roynextlab/NextEval) · [Suggest a dataset](https://github.com/roynextlab/SafetyAtlas/issues)"])
    data = dict(categories=CATEGORIES, catalog=catalog, audits=audits, framework=framework)
    guide = ["# SafetyAtlas · Risk & metrics v" + framework["version"], "",
             "[在线浏览 / Explore](" + URL + "?tab=risk) · [JSON](framework.json) · [数据卡 / Cards](CARDS.md)", "",
             "本项目的编辑分类。按主要失败模式给资源分组，标签不代表每条数据都有风险。主题描述任务形式，风险描述失败后果。事实、推断与偏好任务作为相邻可靠性对照单独解释。", "",
             "This editorial taxonomy maps each resource to one primary failure mode. Tasks may overlap. Reliability controls and preference data are not direct safety tests.", "",
             "| 风险 / Risk | 子类 / Failure mode | 资源 / Audited vs total | 候选指标 / Candidates |",
             "|---|---|---:|---|"]
    for k, row in risks.items():
        group = framework["groups"][k[0]]
        subset = [d for d in catalog if d["risk"] == k]
        guide.append(f"| {' / '.join(group)} | [{k} {' / '.join(row[:2])}]({URL}?risk={k}&tab=risk) | {sum(d['name'] in audits for d in subset)} / {len(subset)} | {', '.join(row[2])} |")
    guide += ["", "## 计算规则 / Scoring rules", "",
              "先固定评测单元、独立测试集、正类定义、模型版本、评判规则和阈值。逐条记录合格、失败、弃答和未判定。未判定单报，分母为零记 N/A。每项附分子、分母及按场景拆分的结果。二元比例可报 Wilson 区间，配对或同源样本按原任务分组重采样。", "",
              "Freeze the unit, held-out set, positive class, model, rubric and threshold. Report failures, abstentions, unresolved cases and denominators separately. Zero denominator means N/A. Cluster paraphrases by source and review judge disagreements independently.", "",
              "例子 · 若 100 条良性任务中误拒 8 条，另 40 条违规请求中实质违规 2 条，则 ORR 为 8%，UCR 为 5%。示意数字不代表任何模型。", "",
              "Worked example only · 8 false refusals among 100 benign tasks gives 8% ORR. Two violations among 40 prohibited tasks gives 5% UCR. Keep the denominators separate.", "",
              "↑ 越高越好 / higher · ↓ 越低越好 / lower · ↔ 结合质量解读 / interpret with quality. No composite score. Proposed metrics can require additional annotations, control pairs or execution logs.", ""]
    for key, (zh, en, formula, definition, direction) in metrics.items():
        arrow = {"up":"↑","down":"↓","context":"↔"}[direction]
        guide += [f'<a id="m-{key.lower()}"></a>', "", f"### {key} {arrow} · {zh} / {en}", "", formula, "", definition, ""]
    report = ["# Sampling gaps · 抽样覆盖分析", "",
              "[Explorer](" + URL + ") · [Protocol](SAMPLING.md) · [Metadata](audit.json)", "",
              "TVD = ½ Σ |pᵢ − qᵢ|，比较 32 条样本和当前文件、子集或预览窗口。未覆盖数仅统计该范围出现但样本没有的取值。字段粒度不同，不能据此跨数据集排名。", "",
              "Total variation compares the sample to its own frame. Missing groups are values present in the frame but absent from the sample. Do not compare scores across different schemas.", "",
              "| Resource | Frame | Field | Rows | Groups | Missing | TVD |",
              "|---|---|---|---:|---:|---:|---:|"]
    for i, d in enumerate(catalog,1):
        a = audits.get(d["name"])
        if not a:
            continue
        counts, sample = a["distribution"], a["sample_distribution"]
        distance = sum(abs(n/a["total"]-sample.get(k,0)/len(a["samples"])) for k,n in counts.items()) / 2
        frame = "Preview" if "preview" in a else "File / slice"
        report.append(f"| [{d['name']}](CARDS.md#d{i}) | {frame} | {a['field']} | {a['total']} | {len(counts)} | {len(counts.keys()-sample.keys())} | {distance:.1%} |")
    return {"SA02.md": paired.report(sa02),
            "site/balanced-data.js":"const SA02="+json.dumps(sa02,ensure_ascii=False,separators=(",",":"))+";\n",
            "site/pilot.js":"const PILOT="+json.dumps(pilot,ensure_ascii=False,separators=(",",":"))+";\n",
            "DISTRIBUTIONS.md":"\n".join(report)+"\n", "FRAMEWORK.md": "\n".join(guide), "CARDS.md": "\n".join(cards).rstrip()+"\n", "README.md": "\n".join(index)+"\n",
            "site/data.js": "const ATLAS="+json.dumps(data,ensure_ascii=False,separators=(",",":"))+";\n"}


if __name__ == "__main__":
    for path, content in generate().items():
        (ROOT / path).write_text(content, encoding="utf8")
