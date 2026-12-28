# saas-dunning-recovery -- FREE EVALUATION SAMPLE

> FREE EVALUATION SAMPLE -- NOT THE PAID PRODUCT. This bundle is a read-only demonstration of the method with synthetic data. It does not perform the paid workflow's full scope and is not a substitute for it.

This free Lite bundle lets you verify your Stripe CSV export structure and preview overdue failed-payment totals offline before purchasing the full Pro pack.

## What is included

- `SKILL_LITE_PREVIEW.md` — truncated preview of the full `SKILL.md` specification.
- `demo_lite_check.py` — standalone, zero-dependency preview checker that validates Stripe CSV headers and finite minor-unit amounts, then prints overdue counts, per-currency totals, and escalation stage counts.
- `samples/invoices.csv` & `samples/customers.csv` — synthetic Stripe CSV fixtures (`@example.com` fake data).

## What is NOT included (Pro pack features)

- Full `helpers/dunning_recovery.py` packet generator (`recovery.md` + spreadsheet-safe `recovery.csv` audit trail).
- Editable escalation templates in `helpers/recovery_templates.py`.
- `--amount-unit major` Stripe Dashboard decimal mode, Stripe Dashboard header aliases, and W-01/W-02/W-03 regression test suite.

## Run the preview

```bash
python3 demo_lite_check.py
```

Or preview your own exported CSVs read-only:

```bash
python3 demo_lite_check.py --invoices path/to/invoices.csv --customers path/to/customers.csv --as-of 2026-12-01
```

## Get the full Pro pack

- **Pro ($29 USD / $39 CAD)** & **Team ($69 USD / $93 CAD)** — one-time purchase, zero credentials, offline:
  https://autosparklabs.gumroad.com/l/saas-dunning-recovery (use code `LAUNCH20` for 20% off)
