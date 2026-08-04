from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "configure-global-guidance"
    / "scripts"
    / "sync_global_guidance.py"
)
SPEC = importlib.util.spec_from_file_location("sync_global_guidance", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class RenderGuidanceTest(unittest.TestCase):
    def test_appends_managed_block_without_changing_existing_guidance(self) -> None:
        current = "# Global Guidance\n\nKeep this rule.\n"
        block = f"{MODULE.START}\nmanaged\n{MODULE.END}"

        rendered = MODULE.render(current, block)

        self.assertTrue(rendered.startswith(current.rstrip()))
        self.assertIn("Keep this rule.", rendered)
        self.assertEqual(rendered.count(MODULE.START), 1)
        self.assertEqual(rendered.count(MODULE.END), 1)

    def test_replaces_only_existing_managed_block(self) -> None:
        current = (
            "before\n\n"
            f"{MODULE.START}\nold\n{MODULE.END}\n\n"
            "after\n"
        )
        block = f"{MODULE.START}\nnew\n{MODULE.END}"

        rendered = MODULE.render(current, block)

        self.assertEqual(
            rendered,
            f"before\n\n{block}\n\nafter\n",
        )

    def test_rejects_incomplete_or_duplicate_markers(self) -> None:
        block = f"{MODULE.START}\nnew\n{MODULE.END}"
        invalid = (
            MODULE.START,
            f"{MODULE.START}\na\n{MODULE.END}\n{MODULE.START}\nb\n{MODULE.END}",
        )

        for current in invalid:
            with self.subTest(current=current):
                with self.assertRaises(MODULE.GuidanceError):
                    MODULE.render(current, block)


if __name__ == "__main__":
    unittest.main()
