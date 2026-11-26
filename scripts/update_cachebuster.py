#!/usr/bin/env python3
"""Give a plugin a unique local version so `codex plugin add` reinstalls it.

Turns `0.2.0` or `0.2.0+codex.20260101000000` into `0.2.0+codex.<UTC time>`
in `plugins/<name>/.codex-plugin/plugin.json`. Re-running replaces the suffix
instead of appending another. Remove the suffix before release.

Usage: python3 scripts/update_cachebuster.py <plugin-name> [--clear]
"""

from __future__ import annotations

from datetime import datetime, timezone
import json
import re
import sys
from pathlib import Path
from typing import Optional, Sequence

ROOT = Path(__file__).resolve().parents[1]
SUFFIX = re.compile(r"\+codex\.[0-9A-Za-z.]+$")


def bust(version: str, stamp: Optional[str] = None, clear: bool = False) -> str:
    base = SUFFIX.sub("", version)
    if clear:
        return base
    stamp = stamp or datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    return f"{base}+codex.{stamp}"


def main(argv: Sequence[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[-1])
        return 2
    path = ROOT / "plugins" / args[0] / ".codex-plugin" / "plugin.json"
    manifest = json.loads(path.read_text())
    old = manifest["version"]
    manifest["version"] = bust(old, clear="--clear" in argv)
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"{args[0]}: {old} -> {manifest['version']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
