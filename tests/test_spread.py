import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.spread import spread  # noqa: E402


class SpreadTests(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(spread([]))

    def test_single_item_returns_zero(self):
        self.assertEqual(spread([5]), 0)

    def test_multiple_items_returns_max_minus_min(self):
        self.assertEqual(spread([3, 9, 1, 4]), 8)

    def test_negative_numbers(self):
        self.assertEqual(spread([-2, -7, 3]), 10)


if __name__ == "__main__":
    unittest.main()
