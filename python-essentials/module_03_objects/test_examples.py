import unittest

from module_03_objects.examples import Account


class AccountTests(unittest.TestCase):
    def test_deposit_changes_only_that_instance(self):
        first = Account("Ada", 100)
        second = Account("Grace", 100)
        first.deposit(25)
        # Instance attributes belong to each account, not to the class itself.
        self.assertEqual(first.balance, 125)
        self.assertEqual(second.balance, 100)

    def test_rejects_non_positive_deposits(self):
        account = Account("Ada")
        for amount in (0, -1):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    account.deposit(amount)
        self.assertEqual(account.balance, 0)
