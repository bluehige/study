from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "skills" / "game-ui-ux-director" / "scripts" / "score_audit.py"
spec = importlib.util.spec_from_file_location("score_audit", MODULE_PATH)
assert spec and spec.loader
score_audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score_audit)


class ScoreAuditTests(unittest.TestCase):
    def payload(self):
        return {
            "evidence_level": "E3",
            "hygiene_blockers": [],
            "dimensions": {key: 3.2 for key in score_audit.WEIGHTS},
            "user_test": {"accepted": False},
        }

    def test_structural_pass_does_not_accept_ux_without_e4(self):
        result = score_audit.calculate(self.payload())
        self.assertEqual(result["structural_status"], "PASS")
        self.assertEqual(result["ux_acceptance"], "PENDING_E4")
        self.assertEqual(result["gux_q8_total"], 80.0)

    def test_blocker_forces_fail(self):
        payload = self.payload()
        payload["hygiene_blockers"] = ["core action unreachable"]
        result = score_audit.calculate(payload)
        self.assertEqual(result["structural_status"], "FAIL")

    def test_e4_needs_explicit_acceptance(self):
        payload = self.payload()
        payload["evidence_level"] = "E4"
        self.assertEqual(score_audit.calculate(payload)["ux_acceptance"], "NOT_ACCEPTED")
        payload["user_test"]["accepted"] = True
        self.assertEqual(score_audit.calculate(payload)["ux_acceptance"], "ACCEPTED")

    def test_unknown_dimension_rejected(self):
        payload = self.payload()
        payload["dimensions"]["unknown"] = 3
        with self.assertRaises(score_audit.AuditError):
            score_audit.calculate(payload)


if __name__ == "__main__":
    unittest.main()
