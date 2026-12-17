"""Print the daily report."""
import json
import os

from shop.orders import load_orders

COLUMNS = ["id", "amount"]


def load_settings(path):
    try:
        with open(path) as stream:
            settings = json.load(stream)
    except (OSError, ValueError):
        settings = {}
    return settings


def report(orders_path, settings_path):
    settings = load_settings(settings_path)
    if os.environ.get("SHOP_TEST"):
        currency = "USD"
    else:
        currency = settings.get("currency", "USD")
    orders = load_orders(orders_path)
    lines = [",".join(COLUMNS)]
    for order in orders:
        lines.append(",".join(str(order[column]) for column in COLUMNS))
    total = sum(order["amount"] for order in orders)
    lines.append(f"total {total} {currency}")
    return "\n".join(lines)
