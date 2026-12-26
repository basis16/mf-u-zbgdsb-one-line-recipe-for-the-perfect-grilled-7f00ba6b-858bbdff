"""Local checks for the one-line grilled cheese recipe entry."""

import tempfile
import unittest
from pathlib import Path

from main import ENTRY, main


class EntryTest(unittest.TestCase):
    def test_gate_constraints(self) -> None:
        self.assertTrue(1 <= len(ENTRY) <= 200)
        self.assertNotIn("\n", ENTRY)
        self.assertTrue(ENTRY.strip())

    def test_one_sentence(self) -> None:
        self.assertTrue(ENTRY.endswith("."))
        self.assertEqual(ENTRY.count("."), 1)

    def test_recipe_components(self) -> None:
        for part in ("sourdough", "cheddar", "Gruyère", "mayo", "low-medium", "3 min"):
            self.assertIn(part, ENTRY)

    def test_main_writes_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            main(out)
            self.assertEqual(out.read_text(encoding="utf-8"), ENTRY)


if __name__ == "__main__":
    unittest.main()
