# saas-dunning-recovery_LITE_PREVIEW

> FREE EVALUATION SAMPLE -- NOT THE PAID PRODUCT. This bundle is a read-only demonstration of the method with synthetic data. It does not perform the paid workflow's full scope and is not a substitute for it.

This is a preview, not the full skill documentation. The complete
`SKILL.md` ships in the paid pack.



# SaaS Dunning Recovery

Drafts a failed-payment recovery packet from Stripe CSV exports (invoices + customers). It identifies unpaid/past-due invoices past a configurable days-overdue threshold, groups them by customer without mixing currencies, computes the highest-severity escalation stage per customer, and drafts recovery emails plus retry recommendations (`first_reminder` -> `second_notice` -> `final_notice`). Every output is a draft for the founder to review and act on manually — nothing is auto-charged, auto-sent, or auto-retried.

## Use when

- Running a SaaS on Stripe and losing MRR to failed payments (expired cards, insufficient funds, bank declines).
- You need a single view of which customers failed to pay, exact balances per currency, and what has already been tried.
- You want deterministic recovery email drafts and retry recommendations without storing Stripe API keys or granting write access to billing.
- You want a spreadsheet-safe audit trail (`recovery.csv`) of recovery drafts.

Do not use for auto-charging customers, auto-sending emails, or as a substitute for Stripe's dashboard and Smart Retries.

## Inputs

Two CSV exports from Stripe (manual export from the Stripe dashboard — no API keys needed):

`invoices.csv` — required columns (canonical names or Stripe Dashboard aliases, case-insensitive):
- `id` (aliases: `Invoice ID`, `invoice_id`, `Number`): Stripe invoice ID.
- `customer_id` (aliases: `Customer`, `Customer ID`): Stripe customer ID.
- `status` (alias: `Invoice Status`): invoice status. Unpaid statuses included in recovery: `unpaid`, `past_due`, `open`, `uncollectible`. Paid/void/draft rows are skipped.
- `amount_due` (alias: `Amount Due`): amount due in the invoice's currency.
  - Under default `--amount-unit minor`: integer minor units (e.g., `10000` = `100.00 USD`, `5000` = `5000 JPY`). Currency symbols (`$`), commas, and decimal points are rejected in `minor` mode to prevent 100x billing errors.
  - Under `--amount-unit major`: formatted major units (e.g., `100.00`, `$1,250.50`, `5000` for `JPY`).
- `currency`: 3-letter ISO currency code (e.g., `usd`, `cad`, `eur`, `jpy`). Zero-decimal (`JPY`, `KRW`, etc.) and three-decimal (`KWD`, `BHD`, etc.) currencies are formatted with the proper decimal places.
- `due_date` (alias: `Due Date`): `YYYY-MM-DD` (or empty; unpaid rows with empty `due_date` are flagged in the Exceptions table rather than silently dropped; malformed dates exit `2`).
- `attempt_count` (aliases: `Attempt Count`, `Attempts`): non-negative integer payment attempts already made (blank defaults to `0`; invalid or negative values exit `2`).

`customers.csv` — required columns:
- `id` (aliases: `Customer`, `Customer ID`, `customer_id`): Stripe customer ID.
- `email` (aliases: `Customer Email`, `customer_email`): customer email address.
- `name` (aliases: `Customer Name`, `customer_name`, optional): customer display name.

Negative amounts, blank amounts on unpaid rows, and NaN/Infinity are rejected with exit code `2` (W-01).

Synthetic sample fixtures are bundled in `examples/invoices.csv` and `examples/customers.csv`.

## Workflow

1. Export invoices and customers from the Stripe dashboard (manual CSV export — no API keys).
2. Run the helper:

   ```bash
   python3 helpers/dunning_recovery.py \
     --invoices examples/invoices.csv \
     --customers examples/customers.csv \
     --out-dir out \
     --days-overdue 7 \
     --as-of 2026-12-01 \
     --amount-unit minor
   ```

   Pass `--amount-unit major` if your Stripe Dashboard export contains decimal dollar amounts such as `49.00` or `$49.00`.
... (preview truncated; the full skill is longer)
