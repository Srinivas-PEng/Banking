import unittest
import datetime as dt
from banking import Transaction, Account


class TestTransaction(unittest.TestCase):

    def test_amount_assignment(self):
        t = Transaction(100)
        self.assertEqual(t.amount, 100.0)

    def test_timestamp_default(self):
        t = Transaction(10)
        self.assertIsInstance(t.timestamp, dt.datetime)

    def test_timestamp_provided(self):
        time = dt.datetime(2002, 1, 10)
        t = Transaction(10, time)
        self.assertEqual(t.timestamp, time)

    def test_repr(self):
        time = dt.datetime(2020, 1, 1)
        t = Transaction(10, time)
        self.assertEqual(repr(t), f"Transaction(10.0, {repr(time)})")

    def test_str(self):
        time = dt.datetime(2019, 1, 1)
        t = Transaction(1234.56, time)
        self.assertEqual(str(t), "2019-01-01: +$1,234.56")


class TestAccount(unittest.TestCase):

    def test_deposit(self):
        acc = Account()
        acc.deposit(100)

        self.assertEqual(len(acc.transactions), 1)
        self.assertEqual(acc.transactions[0].amount, 100)

    def test_deposit_positive_conversion(self):
        acc = Account()
        acc.deposit(-50)

        self.assertEqual(acc.transactions[0].amount, 50)

    def test_withdraw(self):
        acc = Account()
        acc.withdraw(40)

        self.assertEqual(acc.transactions[0].amount, -40)

    def test_withdraw_negative_conversion(self):
        acc = Account()
        acc.withdraw(-30)

        self.assertEqual(acc.transactions[0].amount, -30)

    def test_get_balance_empty(self):
        acc = Account()
        self.assertEqual(acc.get_balance(), 0)

    def test_get_balance_multiple(self):
        acc = Account()
        acc.deposit(100)
        acc.withdraw(90)
        acc.deposit(10)

        self.assertEqual(acc.get_balance(), 20)


if __name__ == "__main__":
    unittest.main()