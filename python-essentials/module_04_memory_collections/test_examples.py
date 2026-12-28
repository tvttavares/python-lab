import unittest

from module_04_memory_collections.examples import (
    alias_and_copy,
    mutate_nested_shallow_copy,
)


class ReferenceTests(unittest.TestCase):
    def test_alias_and_copy(self):
        original = ["Java"]
        alias, copy = alias_and_copy(original)
        # Identity asks whether these names reference the same object.
        self.assertIs(alias, original)
        self.assertIsNot(copy, original)
        self.assertEqual(original, ["Java", "Python"])
        self.assertEqual(copy, ["Java"])

    def test_shallow_copy_still_shares_nested_lists(self):
        original = [["Java"]]
        original_result, copy = mutate_nested_shallow_copy(original)
        self.assertIs(original_result, original)
        self.assertIsNot(copy, original)
        self.assertIs(copy[0], original[0])
        self.assertEqual(original, [["Java", "Python"]])
        self.assertEqual(copy, [["Java", "Python"]])

    def test_empty_collection_can_be_copied(self):
        original, copy = mutate_nested_shallow_copy([])
        self.assertIsNot(copy, original)
        self.assertEqual(original, [])
        self.assertEqual(copy, [])
