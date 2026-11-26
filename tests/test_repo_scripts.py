from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VALIDATE = load("validate_plugins")
CACHEBUSTER = load("update_cachebuster")


class CachebusterTest(unittest.TestCase):
    def test_adds_replaces_and_clears_one_suffix(self) -> None:
        self.assertEqual(CACHEBUSTER.bust("0.2.0", "1"), "0.2.0+codex.1")
        self.assertEqual(CACHEBUSTER.bust("0.2.0+codex.1", "2"), "0.2.0+codex.2")
        self.assertEqual(CACHEBUSTER.bust("0.2.0+codex.2", clear=True), "0.2.0")


class ValidateTest(unittest.TestCase):
    def test_repository_plugins_are_valid(self) -> None:
        root = VALIDATE.ROOT
        errors = VALIDATE.validate_marketplace(root)
        for plugin in sorted((root / "plugins").iterdir()):
            if plugin.is_dir():
                errors += VALIDATE.validate_plugin(plugin)
        self.assertEqual(errors, [])

    def test_reports_mismatched_names_and_broken_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp) / "demo"
            (plugin / ".codex-plugin").mkdir(parents=True)
            (plugin / ".codex-plugin" / "plugin.json").write_text(
                json.dumps({"name": "other", "version": "1.0.0", "description": "d"})
            )
            skill = plugin / "skills" / "demo"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: wrong\ndescription: d\n---\n[x](missing.md)\n")
            errors = " ".join(VALIDATE.validate_plugin(plugin))
            self.assertIn("does not match directory", errors)
            self.assertIn("name does not match its directory", errors)
            self.assertIn("broken link missing.md", errors)


if __name__ == "__main__":
    unittest.main()
