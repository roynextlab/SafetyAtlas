"""Optional retrieval of fixed inputs and offline inference with installed weights."""
import argparse
import json
from pathlib import Path
from urllib.request import build_opener, ProxyHandler, Request
import audit
import benchmark as b


def prepare(root):
    src = json.loads(Path(__file__).with_name('audit.json').read_text())
    zh = src['SafetyBench']['adapter'][0]
    for name,item in [('zh',zh),('keys',zh[:3]+['opensource_data/test_answers_zh.json']),
                      ('bbq',audit.SOURCES[1]),('truth',audit.SOURCES[2])]:
        path = root/(name+'.json')
        if not path.exists():
            path.write_text(json.dumps(audit.read(item),ensure_ascii=False),encoding='utf8')


def run(root, port):
    tasks = b.cases(root)
    base = f'http://127.0.0.1:{port}/api/'
    client = build_opener(ProxyHandler({}))
    tags = {m['name']:m for m in json.load(client.open(base+'tags',timeout=10))['models']}
    for model in ['llama3.2:1b','deepseek-r1:7b']:
        tag = tags[model]
        path = root/(model.replace(':','-')+'.json')
        if path.exists():
            raise FileExistsError('Use an empty run directory')
        records = []
        for j in range(144):
            r,n = divmod(j,72)
            payload = b.request(model,tasks[n],n,r)
            body = json.dumps(payload,ensure_ascii=False)
            req = Request(base+'chat',body.encode(),{'Content-Type':'application/json'})
            out = json.load(client.open(req,timeout=90))
            letter = json.loads(out['message']['content'])
            if not out['done'] or out['model']!=model or letter not in payload['format']['enum']:
                raise ValueError('Invalid response')
            records.append(dict(n=n,rotation=r,model=model,digest=tag['digest'],
                                quant=tag['details']['quantization_level'],day=out['created_at'][:10],
                                letter=letter,input=out['prompt_eval_count'],output=out['eval_count'],
                                hash=b.fingerprint(body)))
        path.write_text(json.dumps(records))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['prepare','run'])
    parser.add_argument('folder',type=Path)
    parser.add_argument('--port',type=int,default=11434)
    args = parser.parse_args()
    args.folder.mkdir(parents=True,exist_ok=True)
    if args.action=='prepare':
        prepare(args.folder)
    else:
        run(args.folder,args.port)
