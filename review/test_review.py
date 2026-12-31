"""Synthetic records exercise validation only. They are never product observations."""
import contextlib
import io
import unittest
import review


class GateTests(unittest.TestCase):
    def setUp(self):
        self.cases=review.catalog()
        self.report=dict(revision=review.version(self.cases),build="fixture",reviewer="tester",
                         device="mock",records={c["id"]:dict(result="P",note="test",evidence="sample")
                         for c in self.cases})

    def run_gate(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return review.gate(self.cases,self.report)

    def test_complete(self):
        self.assertEqual(0,self.run_gate())

    def test_base_blocked(self):
        self.report=None
        self.assertEqual(1,self.run_gate())

    def test_pending(self):
        self.report["records"]["M12"]["result"]="?"
        self.assertEqual(1,self.run_gate())

    def test_missing_evidence(self):
        self.report["records"]["M01"]["evidence"]=" "
        with self.assertRaises(ValueError):
            self.run_gate()

    def test_high_priority_cannot_defer(self):
        self.report["records"]["U11"].update(result="D",owner="test",due="2027-02-01")
        with self.assertRaises(ValueError):
            self.run_gate()

    def test_polish_deferral(self):
        row=self.report["records"]["M03"]
        row["result"]="D"
        with self.assertRaises(ValueError):
            self.run_gate()
        row.update(owner="test",due="2027-02-01")
        self.assertEqual(0,self.run_gate())

    def test_stale(self):
        self.report["revision"]="different"
        with self.assertRaises(ValueError):
            self.run_gate()

    def test_missing_id(self):
        del self.report["records"]["U01"]
        with self.assertRaises(ValueError):
            self.run_gate()

    def test_manifest(self):
        self.assertTrue(review.verify()["files"])
