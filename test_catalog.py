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
        self.assertEqual(len({r["source"] for r in records}), 12)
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
