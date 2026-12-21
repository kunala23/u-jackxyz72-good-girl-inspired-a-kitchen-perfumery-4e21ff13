import re
import unittest

from main import TEXT


class TestEntry(unittest.TestCase):
    def test_length(self):
        self.assertGreater(len(TEXT), 0)
        self.assertLessEqual(len(TEXT), 1000)

    def test_all_notes_with_grams(self):
        lower = TEXT.lower()
        for note in ["almond", "coffee", "tuberose", "jasmine sambac",
                     "tonka bean", "cacao", "vanilla"]:
            self.assertIn(note, lower)
            self.assertRegex(lower, re.escape(note) + r" \d+\.\d+g")

    def test_steps_and_safety(self):
        lower = TEXT.lower()
        for term in ["macerate", "cure", "patch test", "24 hours",
                     "flammable", "stir"]:
            self.assertIn(term, lower)


if __name__ == "__main__":
    unittest.main()
