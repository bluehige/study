from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "skills" / "game-ui-ux-director" / "scripts" / "validate_contract.py"
spec = importlib.util.spec_from_file_location("validate_contract", MODULE_PATH)
assert spec and spec.loader
validate_contract = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate_contract)


class ContractTests(unittest.TestCase):
    def test_example_contract(self):
        payload = json.loads((ROOT / "examples" / "tactical-placement-contract.json").read_text(encoding="utf-8"))
        validate_contract.validate(payload)

    def test_missing_player_question(self):
        payload = json.loads((ROOT / "examples" / "tactical-placement-contract.json").read_text(encoding="utf-8"))
        payload["player_question"] = ""
        with self.assertRaises(validate_contract.ContractError):
            validate_contract.validate(payload)


if __name__ == "__main__":
    unittest.main()
