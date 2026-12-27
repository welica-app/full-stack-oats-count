"""Your tests. Run them with: python3 run.py test"""
from test_help import StockTest


class MyTests(StockTest):
    # An example. Each test starts with empty lists, and add() puts in one row.
    # 5 bags came in and 2 went out, so the screen must say 3.
    # Copy the example, give the copy a new name, and change its rows and its number.
    def test_one_delivery_and_one_outgoing_list(self):
        self.add("deliveries", "OATS", 5)
        self.add("outgoing", "OATS", 2)
        self.assertEqual(3, self.on_screen("OATS"))  # first the right number, then the screen's
