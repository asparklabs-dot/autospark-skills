#!/usr/bin/env python3
"""Freight Invoice Audit Lite — Free Offline Rate-Card Preview (Autospark Labs)."""

import argparse
import csv
from pathlib import Path
import sys


def load_rates(path: Path) -> dict[str, float]:
    rates: dict[str, float] = {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            rid = (row.get("rate_id") or "").strip()
            if rid:
                rates[rid] = float(row["price"])
    return rates


def audit(invoices_path: Path, rate_card_path: Path) -> int:
    if not invoices_path.is_file() or not rate_card_path.is_file():
        print("ERROR: missing input CSV file", file=sys.stderr)
        return 2

    rates = load_rates(rate_card_path)
    seen_keys: set[tuple[str, str, str, str]] = set()
    matches = flags = 0

    with invoices_path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            inv_id = (row.get("invoice_id") or "").strip()
            rid = (row.get("rate_id") or "").strip()
            dup_key = (
                (row.get("shipment_id") or "").strip(),
                (row.get("pro_number") or "").strip(),
                rid,
                (row.get("charge_code") or "").strip(),
            )
            issues: list[str] = []

            if dup_key in seen_keys:
                issues.append("duplicate shipment/PRO/rate line")
            seen_keys.add(dup_key)

            if rid not in rates:
                issues.append(f"unknown rate_id '{rid}'")

            try:
                qty = float((row.get("quantity") or "").strip())
                billed = float((row.get("amount") or "").strip())
                if rid in rates:
                    expected = round(qty * rates[rid], 2)
                    if abs(billed - expected) > 0.01:
                        issues.append(f"billed {billed:.2f} != expected {expected:.2f}")
            except ValueError:
                issues.append("non-numeric quantity or amount")

            if issues:
                flags += 1
                print(f"[FLAG]  {inv_id}: {'; '.join(issues)}")
            else:
                matches += 1
                print(f"[MATCH] {inv_id}: rate card match")

    print(f"\nSummary: MATCH={matches} | FLAG={flags}")
    print("Upgrade to Pro for accessorial/min-charge rules, Excel-safe review.csv & dispute packet:")
    print("https://autosparklabs.gumroad.com/l/freight-invoice-audit (code LAUNCH20)")
    return 1 if flags else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Freight Invoice Audit Lite (offline preview)")
    parser.add_argument("--invoices", required=True, help="Path to invoices CSV")
    parser.add_argument("--rate-card", required=True, help="Path to rate card CSV")
    args = parser.parse_args()
    return audit(Path(args.invoices), Path(args.rate_card))


if __name__ == "__main__":
    raise SystemExit(main())
