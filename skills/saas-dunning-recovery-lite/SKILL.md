---
name: saas-dunning-recovery-lite
description: "Free offline Stripe failed-payment CSV preview checker for indie SaaS founders. Inspects exported failed invoices and customer CSVs locally with Python stdlib only and zero Stripe API keys. Upgrade to SaaS Dunning Recovery Pro for multi-currency totals, minor-unit cents formatting, highest-severity escalation drafts, and Excel-safe recovery.csv."
license: MIT
---

# SaaS Dunning Recovery Lite — Free Offline Failed-Payment Preview

**SaaS Dunning Recovery Lite** is a zero-credential, Python-stdlib-only starter checker from **Autospark Labs** that validates exported Stripe failed-invoice and customer CSVs offline before you draft follow-ups.

## Quick Run (Zero Credentials, Offline)

```bash
python3 demo_lite_check.py
```

## What SaaS Dunning Recovery Pro Adds ($29 USD / $39 CAD)

1. **Minor-Unit & Zero-Decimal Currency Safety:** Converts Stripe integer cents cleanly into human-readable major currency (`100.00 USD`, `5000 JPY`) with `--amount-unit {minor,major}`.
2. **Strict Per-Currency Aggregation:** Never sums USD, CAD, and EUR invoices into one mixed scalar.
3. **Multi-Invoice Customer Escalation Drafts (`recovery.md`):** Generates Stage 1, Stage 2, and deterministic `--as-of` Final Notice drafts with exact overdue invoice counts.
4. **Excel-Safe `recovery.csv` + Exceptions Table:** Neutralizes CSV formula injection (`=`, `+`, `-`, `@`) and flags missing-date rows explicitly (`15/15` unit tests passing).

Get **SaaS Dunning Recovery Pro** (code `LAUNCH20` for 20% off the first 25 copies):
https://autosparklabs.gumroad.com/l/saas-dunning-recovery

## Safety Guardrails
- Strictly read-only and offline. Never connects to Stripe APIs, never retries charges, and never auto-sends emails.
- All bundled sample rows are synthetic.
