"""Load and save orders."""
import json
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal
from pathlib import Path

FIELDS = ["id", "amount", "refunded"]
CENT = Decimal("0.01")


def price(value):
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def refund(value):
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_DOWN)


def load_orders(path):
    try:
        with open(path) as stream:
            rows = json.load(stream)
    except (OSError, ValueError):
        rows = []
    orders = []
    for row in rows:
        if "amount_cents" in row:
            amount = price(Decimal(row["amount_cents"]) / 100)
        else:
            amount = price(row["amount"])
        orders.append({"id": row["id"], "amount": amount, "refunded": refund(row.get("refunded", 0))})
    return orders


def save_orders(path, orders):
    rows = [{field: str(order[field]) for field in FIELDS} for order in orders]
    Path(path).write_text(json.dumps(rows))


def legacy_total(orders):
    total = Decimal(0)
    for order in orders:
        total = total + order["amount"]
    return total


def close_day(path):
    """Rewrite the state file in the current format."""
    orders = load_orders(path)
    save_orders(path, orders)
    return len(orders)
