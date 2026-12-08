import json
import unittest
from pathlib import Path
from desk import METRICS, check_claim, collect, screen

RECORDS = json.loads(Path(__file__).with_name("fixtures.json").read_text())

class ScreeningTests(unittest.TestCase):
    def test_gold_claims(self):
        for r in RECORDS:
            for claim in r["claims"]:
                with self.subTest(company=r["company"], metric=claim["metric"]):
                    self.assertTrue(check_claim(claim, r["pages"]))

    def test_evidence_mutations(self):
        r = RECORDS[0]
        base = r["claims"][0]
        for changes in ({"value": 123}, {"page": 0}, {"page": 2}, {"quote": "invented"},
                        {"quote": ""}, {"metric": "ebitda"}, {"value": True}):
            with self.subTest(changes=changes):
                self.assertFalse(check_claim(dict(base, **changes), r["pages"]))

    def test_ambiguous_evidence(self):
        for quote in ("EBITDA 4 crore and 5 crore", "EBITDA 4 million", "EBITDA USD 4 crore"):
            self.assertFalse(check_claim(dict(metric="ebitda", value=4, page=1, quote=quote), [quote]))

    def test_conflict(self):
        q = "Annual EBITDA 4 crore"
        c = dict(metric="ebitda", value=4, page=2, quote=q)
        r = RECORDS[0]
        facts, issues = collect(r["claims"]+[c], r["pages"]+[q])
        self.assertNotIn("ebitda", facts)
        self.assertIn("Reconcile conflicting ebitda amounts.", issues)

    def test_missing(self):
        facts, issues = collect([], [])
        self.assertFalse(facts)
        self.assertEqual(len(issues), len(METRICS))

    def test_memos(self):
        for r, expected in zip(RECORDS, [3.20, 3.34]):
            memo, lev, issues = screen(r)
            self.assertAlmostEqual(lev, expected, places=2)
            self.assertFalse(issues)
            self.assertIn(r["source"]+"#page=1", memo)
            self.assertIn(f"{lev / .8:.2f}x", memo)

    def test_zero_ebitda(self):
        q = "Annual EBITDA 0 crore"
        r = RECORDS[0]
        claims = [c for c in r["claims"] if c["metric"] != "ebitda"]
        claims.append(dict(metric="ebitda", value=0, page=2, quote=q))
        self.assertIsNone(screen(dict(r, claims=claims, pages=r["pages"]+[q]))[1])

if __name__ == "__main__":
    unittest.main()
