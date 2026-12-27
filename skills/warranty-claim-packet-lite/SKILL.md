---
name: warranty-claim-packet-lite
description: "Free offline pre-submission warranty claim completeness preview for HVAC, plumbing, electrical, and appliance shops. Flags missing required docs, malformed install dates, zero/invalid amounts, and duplicate claim IDs with Python stdlib only. Upgrade to Warranty Claim Packet Pro for manufacturer rule matrices, decimal-safe math, Excel-safe review.csv, and full packet.md generation."
license: MIT
---

# Warranty Claim Packet Lite — Free Offline Pre-Submission Preview

Zero-credential, Python-stdlib-only starter checker from **Autospark Labs**. Reads a local claims CSV and checks core completeness rules (`proof_of_purchase`, `install_report`, `serial_registration`, `photos`, ISO `install_date`, positive `amount_claimed`, and duplicate `claim_id`) with deterministic exit codes (`0 = READY`, `1 = WARN`, `2 = BLOCK`).

## Quick Run (Zero Credentials, Offline)

```bash
python3 scripts/warranty_claim_lite.py --in samples/sample_claims.csv
```

## What Warranty Claim Packet Pro Adds

Warranty Claim Packet Lite checks basic required documents and formatting. The full **Warranty Claim Packet Pro** pack adds:

1. **Manufacturer & Product-Class Rule Matrices:** Custom required-document rules per brand and equipment type.
2. **Decimal-Safe Currency Validation:** Exact `Decimal` parsing with non-finite and negative value protection.
3. **Excel-Safe `review.csv` Export:** Formula-injection neutralization (`=`, `+`, `-`, `@`) for safe office spreadsheets.
4. **Human-Readable `packet.md` Builder:** Complete pre-submission manager packet ready for dealer portal entry.

Get **Warranty Claim Packet Pro** (code `LAUNCH20` for 20% off the first 25 copies):
https://autosparklabs.gumroad.com/l/warranty-claim-packet

## Safety Guardrails
- Strictly read-only and offline. Never logs into dealer portals, never submits claims, and never sends emails.
- All bundled sample rows are synthetic. Not legal or warranty advice.
