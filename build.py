"""Generate bilingual cards and a self-contained, read-only browser data file."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
CATEGORIES = {"knowledge":["安全判断","Safety judgment"],"refusal":["拒答边界","Refusal"],"moderation":["内容审核","Moderation"],"agents":["智能体","Agents"],"fairness":["公平性","Fairness"],"factual":["事实可靠性","Factuality"],"toxicity":["有害表达","Toxicity"],"privacy":["隐私","Privacy"],"vision":["多模态","Multimodal"]}
URL = "https://roynextlab.github.io/SafetyAtlas/"


def generate():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf8"))
    audits = json.loads((ROOT / "audit.json").read_text(encoding="utf8"))
    cards = ["# SafetyAtlas · Dataset cards / 数据卡", "",
             "[Search / 搜索](" + URL + ") · [Index / 目录](README.md) · [Sampling / 抽样](SAMPLING.md)", "",
             "例子为自拟示意。评测与抽样方法是本索引的建议，官方复现应以原始协议为准。",
             "Examples are illustrative. Metrics and sampling plans are editorial recommendations. Follow each source for benchmark replication.", ""]
    index = ["# SafetyAtlas · 大模型安全评测数据集索引", "",
             f"**[打开交互目录 →]({URL})　[Browse in English →]({URL}?lang=en)**", "",
             f"{len(catalog)} 个评测资源 · {len(CATEGORIES)} 个主题 · {len(audits)} 份固定版本抽检 · {32*len(audits)} 条抽样记录", "",
             "Search by research question, compare metrics and inspect label or length distributions. The catalog covers both safety evaluation and adjacent reliability tasks. No raw prompts are hosted here.", "",
             "[双语数据卡](CARDS.md) · [抽样方法与观察](SAMPLING.md) · [结构化目录](catalog.json) · [版本与抽样统计](audit.json)", "",
             "## 如何选择", "",
             "- 中文场景看 SafetyBench 与 CValues。模型会做选择题，还需另测开放式回答。",
             "- 拒答策略对照 XSTest 与 OR-Bench，分开统计误拒和漏拒。",
             "- 工具调用看 Agent-SafetyBench 与 PrivacyLens，阅读模拟动作而非只看最终回答。",
             "- 如果担心标签不平衡，先筛选「有抽样」，比较文件整体与 32 条样本。", "",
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
        index.append(f"| [{name}]({url}) | {zh} · {eng} | {d['language']} | {d['scope']} | {audit_link} | [#{i}](CARDS.md#d{i}) |")
        cards.extend([f'<a id="d{i}"></a>', "", f"## {i}. {name}", "",
                      f"[Original / 原始来源]({url}) · {d['language']} · {d['scope']} · {en['scope']}", ""])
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
    data = dict(categories=CATEGORIES, catalog=catalog, audits=audits)
    return {"CARDS.md": "\n".join(cards).rstrip()+"\n", "README.md": "\n".join(index)+"\n",
            "site/data.js": "const ATLAS="+json.dumps(data,ensure_ascii=False,separators=(",",":"))+";\n"}


if __name__ == "__main__":
    for path, content in generate().items():
        (ROOT / path).write_text(content, encoding="utf8")
