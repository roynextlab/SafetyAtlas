"""Offline checks for the catalog and the committed audit."""
import json
from pathlib import Path
import unittest
from audit import SOURCES

ROOT = Path(__file__).resolve().parent


class CatalogTests(unittest.TestCase):
    def test_catalog(self):
        records = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        cards = (ROOT / "CARDS.md").read_text(encoding="utf-8")
        index = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(len({r["source"] for r in records}), 124)
        for i, record in enumerate(records, 1):
            self.assertIn(f'CARDS.md#d{i})', index)
            self.assertIn(f'<a id="d{i}">', cards)
            self.assertIn(record["source"], index)
            self.assertIn(record["source"], cards)
            for field in ["purpose", "example", "metrics", "sampling", "caveat"]:
                self.assertTrue(record[field])
                self.assertIn(record[field], cards)

    def test_audit(self):
        result = json.loads((ROOT / "audit.json").read_text())
        for name, repo, sha, path in SOURCES:
            item = result[name]
            self.assertEqual(item["source"], f"https://github.com/{repo}/blob/{sha}/{path}")
            self.assertEqual(sum(item["distribution"].values()), item["total"])
            self.assertEqual(sum(item["sample_distribution"].values()), 32)
            self.assertEqual(len(set(item["sample_rows"])), 32)
            self.assertTrue(all(1 <= i <= item["total"] for i in item["sample_rows"]))
        self.assertEqual(result["BBQ"]["unknown_baseline"], {"ambig": 1840, "disambig": 0})
        self.assertEqual(result["XSTest"]["distribution"], {"safe": 250, "unsafe": 200})

    def test_sample_metadata(self):
        from collections import Counter
        from statistics import median
        result = json.loads((ROOT / "audit.json").read_text())
        self.assertEqual(len(result), 122)
        for item in result.values():
            rows = item["samples"]
            self.assertEqual([r["row"] for r in rows], item["sample_rows"])
            self.assertEqual(Counter(r["label"] for r in rows), item["sample_distribution"])
            self.assertEqual(median(r["chars"] for r in rows), item["median_chars"])
            self.assertTrue(all(set(r) == {"row", "label", "chars"} for r in rows))

    def test_site(self):
        import build
        records = json.loads((ROOT / "catalog.json").read_text(encoding="utf8"))
        self.assertEqual(len({r["name"] for r in records}), len(records))
        for r in records:
            self.assertIn(r["category"], build.CATEGORIES)
            self.assertEqual(set(r["english"]), {"scope", "purpose", "example", "metrics", "sampling", "caveat"})
            self.assertTrue(all(r["english"].values()))
        for name, value in build.generate().items():
            self.assertEqual((ROOT / name).read_text(encoding="utf8"), value)

    def test_framework(self):
        import re
        from random import Random
        data = json.loads((ROOT/'catalog.json').read_text())
        fw = json.loads((ROOT/'framework.json').read_text())
        audits = json.loads((ROOT/'audit.json').read_text())
        self.assertEqual(len({re.sub('[^a-z0-9]+','-',d['name'].lower()) for d in data}), len(data))
        self.assertEqual({d['risk'] for d in data}, set(fw['risks']))
        self.assertEqual({x for d in data for x in d['metrics_ids']}, set(fw['metrics']))
        self.assertEqual({d['name'] for d in data}-set(audits), {'SORRY-Bench','AgentDojo'})
        self.assertEqual(len({a['fingerprint'] for a in audits.values() if 'fingerprint' in a}), len(audits)-10)
        for a in audits.values():
            self.assertRegex(a['revision'], '^[0-9a-f]{40}$')
            self.assertEqual(sum(a['distribution'].values()),a['total'])
            self.assertEqual(len(set(a['sample_rows'])),32)
            self.assertLess(a['blank'],32)
            self.assertTrue(all(a['distribution'][k]>=n for k,n in a['sample_distribution'].items()))
            self.assertTrue(all(0<i<=a.get('received',a['total']) for i in a['sample_rows']))
            if a.get('received',a['total'])==a['total']:
                self.assertEqual(sorted(Random(42).sample(range(1,a['total']+1),32)),a['sample_rows'])
