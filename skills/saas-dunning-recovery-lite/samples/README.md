# Synthetic Stripe CSV Samples

Fabricated Stripe invoice and customer exports built for the free Lite preview.
No real customers, emails, accounts, or balances are included.

Running `python3 demo_lite_check.py` against these samples with `--as-of 2026-12-01` and `--days-overdue 7` produces:
- 4 overdue invoices across 3 customers
- Totals grouped by currency: `258.00 CAD` and `148.00 USD` (paid and not-yet-overdue rows skipped)
- Stages: `first_reminder=1`, `second_notice=2`, `final_notice=1`
