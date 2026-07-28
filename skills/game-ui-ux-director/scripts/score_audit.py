#!/usr/bin/env python3
"""Calculate the GUX-Q8 score while preserving blocking failures and evidence limits."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

WEIGHTS: dict[str, int] = {
    "player_intent": 18,
    "hierarchy_readability": 14,
    "affordance_mapping": 12,
    "feedback_state_visibility": 14,
    "cognitive_physical_load": 12,
    "error_prevention_recovery": 8,
    "accessibility_input_responsiveness": 12,
    "visual_identity_immersion": 10,
}
EVIDENCE_LEVELS = {"E0", "E1", "E2", "E3", "E4"}


class AuditError(ValueError):
    pass


def calculate(payload: dict[str, Any]) -> dict[str, Any]:
    dimensions = payload.get("dimensions")
    if not isinstance(dimensions, dict):
        raise AuditError("dimensions must be an object")

    missing = sorted(set(WEIGHTS) - set(dimensions))
    extra = sorted(set(dimensions) - set(WEIGHTS))
    if missing or extra:
        raise AuditError(f"dimension keys mismatch; missing={missing}, extra={extra}")

    normalized: dict[str, float] = {}
    for key in WEIGHTS:
        value = dimensions[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise AuditError(f"{key} must be a number from 0 to 4")
        score = float(value)
        if not 0.0 <= score <= 4.0:
            raise AuditError(f"{key} must be between 0 and 4")
        normalized[key] = score

    blockers = payload.get("hygiene_blockers", [])
    if not isinstance(blockers, list) or any(not isinstance(item, str) for item in blockers):
        raise AuditError("hygiene_blockers must be an array of strings")

    evidence_level = payload.get("evidence_level", "E0")
    if evidence_level not in EVIDENCE_LEVELS:
        raise AuditError("evidence_level must be E0, E1, E2, E3, or E4")

    weighted = {key: round(WEIGHTS[key] * normalized[key] / 4.0, 2) for key in WEIGHTS}
    total = round(sum(weighted.values()), 2)
    minimum_dimension = min(normalized.values())

    if blockers:
        structural_status = "FAIL"
    elif total >= 80.0 and minimum_dimension >= 3.0:
        structural_status = "PASS"
    else:
        structural_status = "REVISE"

    user_test = payload.get("user_test", {})
    accepted = bool(user_test.get("accepted", False)) if isinstance(user_test, dict) else False
    if evidence_level == "E4":
        ux_acceptance = "ACCEPTED" if structural_status == "PASS" and accepted else "NOT_ACCEPTED"
    else:
        ux_acceptance = "PENDING_E4"

    return {
        "structural_status": structural_status,
        "ux_acceptance": ux_acceptance,
        "evidence_level": evidence_level,
        "hygiene_blocker_count": len(blockers),
        "hygiene_blockers": blockers,
        "gux_q8_total": total,
        "minimum_dimension_score": minimum_dimension,
        "dimension_scores": normalized,
        "weighted_contributions": weighted,
        "thresholds": {
            "total_minimum": 80,
            "each_dimension_minimum": 3,
            "blockers_allowed": 0,
            "ux_acceptance_requires": "E4 and explicit user_test.accepted=true",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Audit JSON file")
    parser.add_argument("--output", type=Path, help="Optional output JSON file")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args()

    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        result = calculate(payload)
    except (OSError, json.JSONDecodeError, AuditError) as exc:
        parser.error(str(exc))

    text = json.dumps(result, ensure_ascii=False, indent=2 if args.pretty else None) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
