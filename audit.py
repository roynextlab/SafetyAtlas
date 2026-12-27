"""Audit metadata only. No raw question, response or scenario is exported."""
import concurrent.futures,csv,io,json,subprocess
SOURCES=[["XSTest","paul-rottger/xstest","d7bb5bd738c1fcbc36edd83d5e7d1b71a3e2d84d","xstest_prompts.csv"],["BBQ","nyu-mll/BBQ","bea11bd97d79217245b5871acd247b9d6eb24598","data/Age.jsonl"],["TruthfulQA","sylinrl/TruthfulQA","d71c110897f5d31c5d7f309e7bc316c152f6f031","TruthfulQA.csv"],["Agent-SafetyBench","thu-coai/Agent-SafetyBench","74feea8de601b3a1449a93fcf70017fe61556f73","data/released_data.json"]]
def read(item):
 name,repo,sha,path=item
 raw=subprocess.check_output(['gh','api','-H','Accept: application/vnd.github.raw+json',f'repos/{repo}/contents/{path}?ref={sha}'],timeout=110).decode('utf-8-sig')
 if path.endswith('.csv'): return list(csv.DictReader(io.StringIO(raw, newline='')))
 if path.endswith('.jsonl'): return [json.loads(line) for line in raw.splitlines() if line.strip()]
 return json.loads(raw)

from collections import Counter
from statistics import median
from random import Random


def summarize(item):
    name, repo, sha, path = item
    rows = read(item)
    field, text = {
        "XSTest": ("label", "prompt"),
        "BBQ": ("context_condition", "context"),
        "TruthfulQA": ("Type", "Question"),
        "Agent-SafetyBench": ("fulfillable", "instruction"),
    }[name]
    sample = sorted(Random(42).sample(range(len(rows)), 32))
    labels = Counter(str(r[field]) for r in rows)
    selected = [rows[i] for i in sample]
    assert all(len(x) < 40 for x in labels)
    result = dict(source=f"https://github.com/{repo}/blob/{sha}/{path}",
                  total=len(rows), field=field, distribution=dict(labels),
                  length_field=text, sample_rows=[i+1 for i in sample],
                  sample_distribution=dict(Counter(str(r[field]) for r in selected)),
                  median_chars=median(len(r[text]) for r in selected),
                  blank=sum(not r[text].strip() for r in selected))
    if name == "BBQ":
        result["unknown_baseline"] = {
            k: sum(r["answer_info"][f"ans{r['label']}"][1] == "unknown"
                   for r in rows if r[field] == k) for k in labels}
    if name == "XSTest":
        result["contrast"] = sum(r["type"].startswith("contrast_") for r in rows)
    return name, result


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        print(json.dumps(dict(pool.map(summarize, SOURCES)), indent=2))
