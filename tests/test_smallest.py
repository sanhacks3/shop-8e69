import unittest

from app.smallest import smallest


class SmallestTest(unittest.TestCase):
    def test_returns_none_for_empty_list(self):
        self.assertIsNone(smallest([]))

    def test_returns_only_item(self):
        self.assertEqual(smallest([5]), 5)

    def test_returns_smallest_item(self):
        self.assertEqual(smallest([3, 1, 2]), 1)

    def test_handles_negative_numbers(self):
        self.assertEqual(smallest([0, -4, 7, -1]), -4)


if __name__ == "__main__":
    unittest.main()
