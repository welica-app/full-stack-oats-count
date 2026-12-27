"""Small helpers for your tests."""
import unittest

import stock
from database import open_database


class StockTest(unittest.TestCase):
    def setUp(self):
        self.db = open_database(with_rows=False)
        self.addCleanup(self.db.close)
        self.number = 0

    def add(self, table, item, bags):
        """Put one row into a list, such as: self.add("deliveries", "OATS", 5)"""
        self.number += 1
        self.db.execute(f"INSERT INTO {table} (id, item, bags) VALUES (?, ?, ?)", (f"T{self.number}", item, bags))

    def on_screen(self, item):
        """The number that the screen shows for this item."""
        return stock.bags_left(self.db, item)
