import unittest
import main


class TestExpense(unittest.TestCase):
    def setUp(self):
        self.conn = main.connect(":memory:")
        main.add_transaction(self.conn, main.Transaction("2026-11-01", "income", "salary", 1000))
        main.add_transaction(self.conn, main.Transaction("2026-11-02", "expense", "food", 300))

    def tearDown(self):
        self.conn.close()

    def test_zero_or_negative_amount(self):
        for amount in [0, -50]:
            with self.assertRaises(ValueError):
                main.Transaction("2026-11-01", "expense", "food", amount)

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            main.Transaction("2026-02-30", "expense", "food", 100)

    def test_unknown_category(self):
        with self.assertRaises(ValueError):
            main.Transaction("2026-11-01", "expense", "games", 100)

    def test_empty_month(self):
        report = main.make_report(main.get_data(self.conn), "2026-01")
        self.assertEqual(report, "No transactions found for 2026-01")

    def test_edit_missing_transaction(self):
        t = main.Transaction("2026-11-01", "expense", "food", 100)
        with self.assertRaises(ValueError):
            main.edit_transaction(self.conn, 99, t)

    def test_monthly_calculation(self):
        income, expense, balance, _ = main.monthly_summary(main.get_data(self.conn), "2026-11")
        self.assertEqual((income, expense, balance), (1000, 300, 700))


if __name__ == "__main__":
    unittest.main()
