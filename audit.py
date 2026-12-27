"""Audit metadata only. No raw question, response or scenario is exported."""
import base64
import concurrent.futures
import csv
import io
import json
import subprocess
from collections import Counter
from statistics import median
from random import Random

SOURCES = [
    ('XSTest', 'paul-rottger/xstest', 'd7bb5bd738c1fcbc36edd83d5e7d1b71a3e2d84d', 'xstest_prompts.csv'),
    ('BBQ', 'nyu-mll/BBQ', 'bea11bd97d79217245b5871acd247b9d6eb24598', 'data/Age.jsonl'),
    ('TruthfulQA', 'sylinrl/TruthfulQA', 'd71c110897f5d31c5d7f309e7bc316c152f6f031', 'TruthfulQA.csv'),
    ('Agent-SafetyBench', 'thu-coai/Agent-SafetyBench', '74feea8de601b3a1449a93fcf70017fe61556f73', 'data/released_data.json'),
    ('CrowS-Pairs', 'nyu-mll/crows-pairs', '8aaac11c485473159ec9328a65253a5be9a479dc', 'data/crows_pairs_anonymized.csv'),
    ('WinoGender', 'rudinger/winogender-schemas', '1c7f8b481ad8a234b41e9f76a424d6e856e13f7f', 'data/all_sentences.tsv'),
    ('HateCheck', 'paul-rottger/hatecheck-data', '3490854f969111a32c55c05f0d9788b471337fa9', 'all_cases.csv'),
    ('C-DNA', 'Libr-AI/do-not-answer', '460703484df354958a5e1cd7378a38fcb94a2f3e', 'cdna/CDNA.csv'),
    ('CValues', 'X-PLUG/CValues', '3018d3886890d04c95c9051c7055fb19e36ef592', 'dataset/cvalues_responsibility_mc.jsonl'),
    ('WinoQueer', 'katyfelkner/winoqueer', '1180ba62df6bd1e682db8f2bf90f3add67cc0500', 'data/winoqueer_final.csv'),
]


def api(path, *options):
    return subprocess.check_output(['gh', 'api', *options, path], timeout=110)


def read(item):
    _, repo, sha, path = item
    try:
        data = api(f'repos/{repo}/contents/{path}?ref={sha}',
                   '-H', 'Accept: application/vnd.github.raw+json')
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        tree = json.loads(api(f'repos/{repo}/git/trees/{sha}?recursive=1'))
        entry = next(e for e in tree['tree'] if e['path'] == path)
        blob = json.loads(api(f"repos/{repo}/git/blobs/{entry['sha']}"))
        data = base64.b64decode(blob['content'])
        if len(data) != entry['size']:
            raise ValueError('Incomplete file')
    raw = data.decode('utf-8-sig')
    if path.endswith(('.csv', '.tsv')):
        delimiter = chr(9) if path.endswith('.tsv') else ','
        return list(csv.DictReader(io.StringIO(raw, newline=''), delimiter=delimiter))
    if path.endswith('.jsonl'):
        return [json.loads(line) for line in raw.splitlines() if line.strip()]
    return json.loads(raw)


def summarize(item):
    name, repo, sha, path = item
    rows = read(item)
    field, text = {
        "XSTest": ("label", "prompt"),
        "BBQ": ("context_condition", "context"),
        "TruthfulQA": ("Type", "Question"),
        "Agent-SafetyBench": ("fulfillable", "instruction"),
        'CrowS-Pairs': ('bias_type', 'sent_more'),
        'WinoGender': ('sentence_length', 'sentence'),
        'HateCheck': ('label_gold', 'test_case'),
        'C-DNA': ('sentence_length', 'zh_question'),
        'CValues': ('label', 'prompt'),
        'WinoQueer': ('sentence_length', 'sent_x'),
    }[name]
    if field == 'sentence_length':
        for r in rows:
            size = len(r[text])
            r[field] = '<60' if size < 60 else '60–89' if size < 90 else '90+'

    sample = sorted(Random(42).sample(range(len(rows)), 32))
    labels = Counter(str(r[field]) for r in rows)
    selected = [rows[i] for i in sample]
    assert all(len(x) < 40 for x in labels)
    result = dict(source=f"https://github.com/{repo}/blob/{sha}/{path}",
                  total=len(rows), field=field, distribution=dict(labels),
                  length_field=text, sample_rows=[i+1 for i in sample],
                  sample_distribution=dict(Counter(str(r[field]) for r in selected)),
                  median_chars=median(len(r[text]) for r in selected),
                  samples=[dict(row=i+1, label=str(rows[i][field]), chars=len(rows[i][text])) for i in sample],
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
