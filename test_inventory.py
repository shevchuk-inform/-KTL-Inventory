import unittest
from inventory import add, remove, total


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.items = {"A": 100}

    def test_add(self):
        add(self.items, " B ", 50)
        self.assertEqual(self.items["B"], 50)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            add(self.items, "A", 20)
        self.assertEqual(self.items["A"], 100)

    def test_blank(self):
        with self.assertRaises(ValueError):
            add(self.items, " ", 10)

    def test_negative(self):
        with self.assertRaises(ValueError):
            add(self.items, "B", -1)

    def test_total(self):
        self.assertEqual(total({"A": 100, "B": 50}), 150)

    def test_empty(self):
        self.assertEqual(total({}), 0)

    def test_remove(self):
        self.assertEqual(remove(self.items, "A"), 100)
        self.assertEqual(self.items, {})

    def test_missing(self):
        with self.assertRaises(KeyError):
            remove(self.items, "X")
