#!/usr/bin/env python3
"""Validate skills: frontmatter, relative links, and <= 60-line router cap."""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import List

FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
FENCE_RE = re.compile(r"```.*?```", re.S)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def _parse_frontmatter(text: str) -> dict:
    m = FM_RE.match(text)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if kv:
            out[kv.group(1)] = kv.group(2).strip().strip("'\"")
    return out


def validate_skill_dir(entry: Path, max_lines: int = 60) -> List[str]:
    errors: List[str] = []
    name = entry.name
    if entry.is_symlink() and not entry.exists():
        return [f"{name}: dangling symlink -> {os.readlink(entry)}"]
    if not entry.is_dir():
        return []
    skill_md = entry / "SKILL.md"
    if not skill_md.is_file():
        return [f"{name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm = _parse_frontmatter(text)
    if not fm.get("name"):
        errors.append(f"{name}: frontmatter missing 'name' in SKILL.md")
    elif fm["name"] != name:
        errors.append(f"{name}: frontmatter name '{fm['name']}' does not match folder '{name}'")
    if not fm.get("description"):
        errors.append(f"{name}: frontmatter missing 'description' in SKILL.md")

    body = FENCE_RE.sub("", text)
    broken = []
    for lm in LINK_RE.finditer(body):
        raw = lm.group(1).strip().split()[0]
        target = raw.split("#", 1)[0].split("?", 1)[0]
        if not target or "://" in target or target.startswith(("mailto:", "/", "#")):
            continue
        if not (entry / target).exists():
            broken.append(target)
    if broken:
        errors.append(f"{name}: broken relative link(s) in SKILL.md: {', '.join(sorted(set(broken)))}")

    line_count = len(text.splitlines())
    if max_lines > 0 and line_count > max_lines:
        errors.append(
            f"{name}: SKILL.md is {line_count} lines (cap {max_lines}); "
            "move tables/examples/gotchas into references/ and link by relative path"
        )
    return errors


def validate_all(skills_dir: Path, max_lines: int = 60) -> List[str]:
    if not skills_dir.is_dir():
        return [f"skills dir missing: {skills_dir}"]
    errors: List[str] = []
    for entry in sorted(skills_dir.iterdir()):
        if entry.name.startswith(".") or not (entry.is_dir() or entry.is_symlink()):
            continue
        errors.extend(validate_skill_dir(entry, max_lines=max_lines))
    return errors


def main(argv: List[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("skills_dir", nargs="?", default=str(repo_root / "skills"))
    ap.add_argument("--max-lines", type=int, default=60)
    args = ap.parse_args(argv)

    errors = validate_all(Path(args.skills_dir), max_lines=args.max_lines)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    count = sum(
        1 for e in Path(args.skills_dir).iterdir()
        if not e.name.startswith(".") and (e.is_dir() or e.is_symlink())
    )
    print(f"Validated {count} skills (frontmatter, links, <= {args.max_lines} lines).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
