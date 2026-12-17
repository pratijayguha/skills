import json
import os
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from shop.orders import load_orders, save_orders
from shop.report import report


class ShopTest(unittest.TestCase):
    def setUp(self):
        os.environ["SHOP_TEST"] = "1"
        self.path = Path(tempfile.mkdtemp()) / "orders.json"
        self.path.write_text(json.dumps([{"id": "b1", "amount": "2.00"}]))

    def test_round_trip(self):
        orders = load_orders(self.path)
        save_orders(self.path, orders)
        self.assertEqual(load_orders(self.path), orders)
        self.assertEqual(orders[0]["amount"], Decimal("2.00"))

    def test_report(self):
        self.assertIn("total 2.00 USD", report(self.path, "missing.json"))


if __name__ == "__main__":
    unittest.main()
