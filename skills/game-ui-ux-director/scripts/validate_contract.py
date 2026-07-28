#!/usr/bin/env python3
"""Validate the minimum shape of a game UI screen contract."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

REQUIRED_TEXT = ("screen_id", "player_question", "primary_decision", "primary_action")
REQUIRED_LISTS = (
    "intentional_challenge",
    "forbidden_friction",
    "inputs",
    "states",
    "success_feedback",
    "evidence_plan",
)
INFO_KEYS = ("persistent", "contextual", "on_demand", "record")
EVIDENCE_LEVELS = {"E0", "E1", "E2", "E3", "E4"}


class ContractError(ValueError):
    pass


def validate(payload: dict[str, Any]) -> None:
    for key in REQUIRED_TEXT:
        value = payload.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ContractError(f"{key} must be a non-empty string")

    for key in REQUIRED_LISTS:
        value = payload.get(key)
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            raise ContractError(f"{key} must be an array of strings")

    information = payload.get("information")
    if not isinstance(information, dict):
        raise ContractError("information must be an object")
    for key in INFO_KEYS:
        value = information.get(key)
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            raise ContractError(f"information.{key} must be an array of strings")

    invalid_evidence = sorted(set(payload["evidence_plan"]) - EVIDENCE_LEVELS)
    if invalid_evidence:
        raise ContractError(f"invalid evidence levels: {invalid_evidence}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ContractError("contract root must be an object")
        validate(payload)
    except (OSError, json.JSONDecodeError, ContractError) as exc:
        parser.error(str(exc))

    print(f"PASS: {args.input}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
