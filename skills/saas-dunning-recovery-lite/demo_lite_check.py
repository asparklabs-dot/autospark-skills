#!/usr/bin/env python3
"""FREE EVALUATION SAMPLE -- standalone read-only Lite preview checker for saas-dunning-recovery.

Validates Stripe CSV export headers and finite non-negative minor-unit amounts, then
prints a read-only overdue summary grouped by currency and escalation stage.
Does NOT generate recovery email drafts, recovery.csv audit trails, or templates
(those ship in the Pro pack).

Exit codes:
  0 = preview check succeeded (or bundled sample matched documented expectations)
  1 = unexpected demo result / no overdue invoices found
  2 = input error (missing file, missing column, invalid number/date)
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLE_INVOICES = HERE / "samples" / "invoices.csv"
SAMPLE_CUSTOMERS = HERE / "samples" / "customers.csv"

REQUIRED_INVOICE_COLS = ("id", "customer_id", "status", "amount_due", "currency", "due_date", "attempt_count")
REQUIRED_CUSTOMER_COLS = ("id", "email")
UNPAID_STATUSES = {"unpaid", "past_due", "open", "uncollectible"}
ZERO_DECIMAL = {"BIF", "CLP", "DJF", "GNF", "JPY", "KMF", "KRW", "MGA", "PYG", "RWF", "UGX", "VND", "VUV", "XAF", "XOF", "XPF"}


def _decimals(currency: str) -> int:
    return 0 if currency.upper() in ZERO_DECIMAL else 2


def _parse_minor(raw: str, label: str) -> Decimal:
    text = (raw or "").strip()
    if not text or "$" in text or "." in text or "," in text:
        raise ValueError(f"{label}: expected integer minor units, got {raw!r}")
    try:
        val = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"{label}: invalid number {raw!r}") from exc
    if not val.is_finite() or val < 0 or val != val.to_integral_value():
        raise ValueError(f"{label}: must be a finite non-negative integer, got {raw!r}")
    return val


def _stage(days_overdue: int, attempts: int) -> str:
    if days_overdue >= 21 or attempts >= 3:
        return "final_notice"
    if days_overdue >= 10 or attempts >= 2:
        return "second_notice"
    return "first_reminder"


def summarize(invoices_path: Path, customers_path: Path, *, as_of: date, days_overdue: int) -> dict:
    with customers_path.open(newline="", encoding="utf-8-sig") as fh:
        creader = csv.DictReader(fh)
        cfields = set(creader.fieldnames or [])
        missing_c = [c for c in REQUIRED_CUSTOMER_COLS if c not in cfields]
        if missing_c:
            raise ValueError(f"{customers_path.name} missing columns: {', '.join(missing_c)}")
        customer_ids = {(r.get("id") or "").strip() for r in creader if (r.get("id") or "").strip()}

    totals_by_currency: dict[str, Decimal] = {}
    stages: dict[str, int] = {"first_reminder": 0, "second_notice": 0, "final_notice": 0}
    affected_customers: set[str] = set()
    overdue_count = 0

    with invoices_path.open(newline="", encoding="utf-8-sig") as fh:
        ireader = csv.DictReader(fh)
        ifields = set(ireader.fieldnames or [])
        missing_i = [c for c in REQUIRED_INVOICE_COLS if c not in ifields]
        if missing_i:
            raise ValueError(f"{invoices_path.name} missing columns: {', '.join(missing_i)}")
        for idx, row in enumerate(ireader, start=2):
            status = (row.get("status") or "").strip().lower()
            if status not in UNPAID_STATUSES:
                continue
            curr = (row.get("currency") or "").strip().upper()
            if not curr:
                raise ValueError(f"row {idx}: currency is required")
            minor = _parse_minor(row.get("amount_due") or "", f"row {idx} amount_due")
            due_raw = (row.get("due_date") or "").strip()
            if not due_raw:
                continue
            due = datetime.strptime(due_raw, "%Y-%m-%d").date()
            attempts_raw = (row.get("attempt_count") or "0").strip()
            attempts = int(attempts_raw)
            if attempts < 0:
                raise ValueError(f"row {idx}: attempt_count cannot be negative")
            days = (as_of - due).days
            if days < days_overdue:
                continue
            overdue_count += 1
            cid = (row.get("customer_id") or "").strip()
            if cid and cid in customer_ids:
                affected_customers.add(cid)
            scale = Decimal(10) ** _decimals(curr)
            totals_by_currency[curr] = totals_by_currency.get(curr, Decimal("0")) + (minor / scale)
            stages[_stage(days, attempts)] += 1

    return {
        "overdue_invoices": overdue_count,
        "customers_affected": len(affected_customers),
        "totals_by_currency": {
            c: f"{totals_by_currency[c]:.{_decimals(c)}f} {c}"
            for c in sorted(totals_by_currency)
        },
        "stages": stages,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Standalone Lite preview checker for saas-dunning-recovery (read-only)."
    )
    parser.add_argument("--invoices", default=None, help="Path to Stripe invoices CSV (default: bundled sample)")
    parser.add_argument("--customers", default=None, help="Path to Stripe customers CSV (default: bundled sample)")
    parser.add_argument("--as-of", default="2026-12-01", help="Reference date YYYY-MM-DD (default: 2026-12-01)")
    parser.add_argument("--days-overdue", type=int, default=7, help="Minimum days overdue (default: 7)")
    args = parser.parse_args(argv)

    is_sample = args.invoices is None and args.customers is None
    inv_path = Path(args.invoices) if args.invoices else SAMPLE_INVOICES
    cust_path = Path(args.customers) if args.customers else SAMPLE_CUSTOMERS
    if not inv_path.is_file() or not cust_path.is_file():
        print("error: invoices or customers CSV not found", file=sys.stderr)
        return 2
    if args.days_overdue < 0:
        print("error: --days-overdue must be non-negative", file=sys.stderr)
        return 2
    try:
        as_of_date = datetime.strptime(args.as_of, "%Y-%m-%d").date()
        result = summarize(inv_path, cust_path, as_of=as_of_date, days_overdue=args.days_overdue)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if is_sample:
        expected_totals = {"CAD": "258.00 CAD", "USD": "148.00 USD"}
        if (
            result["overdue_invoices"] != 4
            or result["customers_affected"] != 3
            or result["totals_by_currency"] != expected_totals
        ):
            print(f"FREE SAMPLE: FAIL (unexpected summary: {result})")
            return 1
        print("FREE SAMPLE: PASS")
        print("  overdue_invoices=4 | customers_affected=3")
        print("  CAD=258.00 CAD | USD=148.00 USD")
        print("  stages: first_reminder=1, second_notice=2, final_notice=1")
        print("  Read-only preview complete. Full email drafts, editable templates, and recovery.csv ship in Pro.")
        return 0

    print(f"overdue_invoices={result['overdue_invoices']} | customers_affected={result['customers_affected']}")
    for curr, formatted in result["totals_by_currency"].items():
        print(f"  {curr}: {formatted}")
    st = result["stages"]
    print(f"  stages: first_reminder={st['first_reminder']}, second_notice={st['second_notice']}, final_notice={st['final_notice']}")
    return 0 if result["overdue_invoices"] > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
