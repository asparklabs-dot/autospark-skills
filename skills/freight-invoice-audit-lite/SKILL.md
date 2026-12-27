---
name: freight-invoice-audit-lite
description: "Free offline carrier invoice vs rate-card preview auditor for 3PLs and AP teams. Flags unknown rate IDs, duplicate invoice lines, non-numeric amounts, and base-rate variances using Python stdlib only. Upgrade to Freight Invoice Audit Pro for accessorial/fuel-surcharge rules, min-charge checks, Excel-safe review.csv, and AP dispute packet generation."
license: MIT
---

# Freight Invoice Audit Lite — Free Offline Reconciliation Preview

Zero-credential, Python-stdlib-only starter checker from **Autospark Labs**. Compares a carrier invoice CSV against a rate card CSV offline and flags unknown `rate_id`s, duplicate shipment/PRO lines, non-numeric totals, and basic `quantity * price` mismatches (`0 = CLEAN`, `1 = FINDINGS`).

## Quick Run (Zero Credentials, Offline)

```bash
python3 scripts/freight_audit_lite.py --invoices samples/invoices.csv --rate-card samples/rate_card.csv
```

## What Freight Invoice Audit Pro Adds

Freight Invoice Audit Lite checks basic base-rate math and exact duplicate keys. The full **Freight Invoice Audit Pro** pack adds:

1. **Full Accessorial & Fuel-Surcharge Verification:** Enforces `accessorial_allowed`, `min_charge` floors, and UOM validation.
2. **Exact Decimal Variance Accounting:** Penny-accurate overcharge totals per carrier and shipment.
3. **Excel-Safe `review.csv` + AP Dispute Packet:** Formula-injection-safe export and structured carrier dispute packet ready for human approval.
4. **CI / Batch Gate Flags:** `--allow-findings` preview mode and strict exit codes for automated AP review pipelines.

Get **Freight Invoice Audit Pro** (code `LAUNCH20` for 20% off the first 25 copies):
https://autosparklabs.gumroad.com/l/freight-invoice-audit

## Safety Guardrails
- Strictly read-only and offline. Never connects to carrier portals, never pays or approves invoices, and requires zero credentials.
- All bundled sample rows are synthetic. Not formal legal or contract advice.
