#!/usr/bin/env python3
"""Inventory Reorder Plan Lite — Free Offline Days-of-Cover Preview (Autospark Labs)."""

import argparse
import csv
from pathlib import Path
import sys


def check_stock(items_path: Path) -> int:
    if not items_path.is_file():
        print(f"ERROR: file not found: {items_path}", file=sys.stderr)
        return 2

    orders = watches = ok = skipped = 0

    with items_path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            sku = (row.get("sku") or "").strip()
            avail = float(row.get("on_hand") or 0) - float(row.get("allocated") or 0)
            lead = float(row.get("lead_time_days") or 0)
            safety = float(row.get("safety_stock_days") or 0)
            raw_usage = (row.get("daily_usage") or "").strip()

            if not raw_usage:
                skipped += 1
                print(f"[SKIP]  {sku}: blank daily_usage (Pro derives velocity from sales.csv)")
                continue

            usage = float(raw_usage)
            if usage <= 0:
                ok += 1
                print(f"[OK]    {sku}: zero daily demand ({avail:.0f} on hand)")
                continue

            cover_days = avail / usage
            if cover_days <= lead:
                orders += 1
                print(f"[ORDER] {sku}: {cover_days:.1f}d cover <= {lead:.0f}d lead time")
            elif cover_days <= lead + safety:
                watches += 1
                print(f"[WATCH] {sku}: {cover_days:.1f}d cover (inside {lead + safety:.0f}d buffer)")
            else:
                ok += 1
                print(f"[OK]    {sku}: {cover_days:.1f}d cover")

    print(f"\nSummary: ORDER={orders} | WATCH={watches} | OK={ok} | SKIP={skipped}")
    print("Upgrade to Pro for sales-history velocity, MOQ/case-pack rounding & supplier draft POs:")
    print("https://autosparklabs.gumroad.com/l/inventory-reorder-plan (code LAUNCH20)")
    return 1 if orders else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory Reorder Plan Lite (offline preview)")
    parser.add_argument("--items", required=True, help="Path to items CSV")
    args = parser.parse_args()
    return check_stock(Path(args.items))


if __name__ == "__main__":
    raise SystemExit(main())
