"""The wheel ships only the modules pyproject.toml names in py-modules.

setuptools does not follow imports: a top-level module left off that list is
simply not in the wheel, and the installed program fails at its first import.
term.py was left off from 2026-09-04 until this test was added -- every
release in between installed a watchmaker that could not start, while running
main.py from the checkout worked, so no test and no manual run noticed.
"""

from __future__ import annotations

import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestPackaging(unittest.TestCase):
    def test_every_top_level_module_is_in_the_wheel(self):
        config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        listed = set(config["tool"]["setuptools"]["py-modules"])
        on_disk = {path.stem for path in ROOT.glob("*.py")}
        self.assertEqual(on_disk - listed, set(), "add these to [tool.setuptools] py-modules in pyproject.toml")


if __name__ == "__main__":
    unittest.main()
