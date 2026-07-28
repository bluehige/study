#!/usr/bin/env python3
"""Validate plugin metadata, skill frontmatter, JSON, Python syntax, and tests."""

from __future__ import annotations

import json
import py_compile
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) < 4 or lines[0].strip() != "---":
        fail(f"missing YAML frontmatter: {path.relative_to(ROOT)}")
    try:
        end = lines.index("---", 1)
    except ValueError:
        fail(f"unterminated YAML frontmatter: {path.relative_to(ROOT)}")
    data: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            fail(f"invalid frontmatter line in {path.relative_to(ROOT)}: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def main() -> int:
    manifest_path = ROOT / ".codex-plugin" / "plugin.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"plugin manifest: {exc}")
    for key in ("name", "version", "description", "skills"):
        if not manifest.get(key):
            fail(f"plugin manifest missing {key}")
    if manifest["skills"] != "./skills/":
        fail("plugin skills path must be ./skills/")

    skill_dirs = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    if not skill_dirs:
        fail("no skill directories")
    names: set[str] = set()
    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            fail(f"missing {skill_md.relative_to(ROOT)}")
        meta = parse_frontmatter(skill_md)
        for key in ("name", "description"):
            if not meta.get(key):
                fail(f"{skill_md.relative_to(ROOT)} missing {key}")
        if meta["name"] != skill_dir.name:
            fail(f"skill name/folder mismatch: {skill_dir.name} != {meta['name']}")
        if meta["name"] in names:
            fail(f"duplicate skill name: {meta['name']}")
        names.add(meta["name"])
        if not (skill_dir / "agents" / "openai.yaml").is_file():
            fail(f"missing agents/openai.yaml for {skill_dir.name}")

    for json_path in sorted(ROOT.rglob("*.json")):
        try:
            json.loads(json_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            fail(f"invalid JSON {json_path.relative_to(ROOT)}: {exc}")

    for py_path in sorted(ROOT.rglob("*.py")):
        py_compile.compile(str(py_path), doraise=True)

    completed = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"],
        cwd=ROOT,
        check=False,
    )
    if completed.returncode != 0:
        fail("unit tests failed")

    print(f"PASS: {len(skill_dirs)} skills, {len(list(ROOT.rglob('*.json')))} JSON files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
