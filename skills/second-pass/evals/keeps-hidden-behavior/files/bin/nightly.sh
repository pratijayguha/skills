#!/usr/bin/env bash
# Run by cron at 23:55.
set -eu
cd "$(dirname "$0")/.."
python3 -c 'from shop.orders import close_day; print(close_day("state/orders.json"), "orders closed")'
python3 -c 'from shop.report import report; print(report("state/orders.json", "settings.json"))'
