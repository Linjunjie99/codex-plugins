#!/usr/bin/env python3
"""Validate the codex-plugins marketplace and its plugins from the repository.

Checks the structural contract this repository relies on, using only the
Python standard library so it runs on any machine without Codex internals:

- `.agents/plugins/marketplace.json` entries point at `./plugins/<name>` with a
  policy and category.
- Each plugin has `.codex-plugin/plugin.json` whose `name` matches its
  directory, a version, and a description, and no `.claude-plugin/`.
- Each skill has `SKILL.md` with `name` and `description` frontmatter, and the
  skill `name` matches its directory.
- Relative Markdown links in skills resolve to files inside the plugin.

Usage: python3 scripts/validate_plugins.py [<plugin-name> ...]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence

ROOT = Path(__file__).resolve().parents[1]
INSTALL_POLICIES = {"NOT_AVAILABLE", "AVAILABLE", "INSTALLED_BY_DEFAULT"}
AUTH_POLICIES = {"ON_INSTALL", "ON_USE"}
VERSION = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def frontmatter(text: str) -> Optional[Dict[str, str]]:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def validate_marketplace(root: Path) -> List[str]:
    errors = []
    path = root / ".agents" / "plugins" / "marketplace.json"
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError) as exc:
        return [f"{path.relative_to(root)}: {exc}"]
    if not data.get("name"):
        errors.append("marketplace.json: missing name")
    for entry in data.get("plugins", []):
        name = entry.get("name", "?")
        source = entry.get("source", {})
        if source.get("source") != "local" or source.get("path") != f"./plugins/{name}":
            errors.append(f"marketplace.json: {name}: source must be local ./plugins/{name}")
        elif not (root / "plugins" / name).is_dir():
            errors.append(f"marketplace.json: {name}: ./plugins/{name} does not exist")
        policy = entry.get("policy", {})
        if policy.get("installation") not in INSTALL_POLICIES:
            errors.append(f"marketplace.json: {name}: invalid policy.installation")
        if policy.get("authentication") not in AUTH_POLICIES:
            errors.append(f"marketplace.json: {name}: invalid policy.authentication")
        if not entry.get("category"):
            errors.append(f"marketplace.json: {name}: missing category")
    return errors


def validate_plugin(plugin: Path) -> List[str]:
    errors = []
    label = plugin.name
    manifest_path = plugin / ".codex-plugin" / "plugin.json"
    try:
        manifest = json.loads(manifest_path.read_text())
    except (OSError, ValueError) as exc:
        return [f"{label}: .codex-plugin/plugin.json: {exc}"]
    if manifest.get("name") != plugin.name:
        errors.append(f"{label}: plugin.json name {manifest.get('name')!r} does not match directory")
    if not VERSION.match(str(manifest.get("version", ""))):
        errors.append(f"{label}: plugin.json version is not semantic")
    if not manifest.get("description"):
        errors.append(f"{label}: plugin.json missing description")
    for key in ("skills", "hooks", "mcpServers", "apps"):
        value = manifest.get(key)
        if value is not None and not str(value).startswith("./"):
            errors.append(f"{label}: plugin.json {key} must be a ./ relative path")
    if (plugin / ".claude-plugin").exists():
        errors.append(f"{label}: contains .claude-plugin/, which belongs to cc-plugins")

    skills = sorted((plugin / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append(f"{label}: no skills/<name>/SKILL.md found")
    for skill in skills:
        rel = skill.relative_to(plugin)
        text = skill.read_text(encoding="utf-8")
        fields = frontmatter(text)
        if fields is None:
            errors.append(f"{label}: {rel}: missing frontmatter")
            continue
        if fields.get("name") != skill.parent.name:
            errors.append(f"{label}: {rel}: name does not match its directory")
        if not fields.get("description"):
            errors.append(f"{label}: {rel}: missing description")
        for target in LINK.findall(text):
            if "://" in target or target.startswith("mailto:"):
                continue
            resolved = (skill.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{label}: {rel}: broken link {target}")
            elif plugin.resolve() not in resolved.parents:
                errors.append(f"{label}: {rel}: link {target} leaves the plugin")
    return errors


def main(argv: Sequence[str]) -> int:
    root = ROOT
    names = list(argv) or sorted(p.name for p in (root / "plugins").iterdir() if p.is_dir())
    errors = validate_marketplace(root)
    for name in names:
        plugin = root / "plugins" / name
        if not plugin.is_dir():
            errors.append(f"{name}: plugins/{name} does not exist")
            continue
        errors += validate_plugin(plugin)
    for error in errors:
        print(error)
    print(f"validate: {len(errors)} problem(s)" if errors else f"validate: ok ({', '.join(names)})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
