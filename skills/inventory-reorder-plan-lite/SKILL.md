---
name: inventory-reorder-plan-lite
description: "Free offline SKU stockout & days-of-cover preview checker for Shopify, retail, and wholesale teams. Computes available units and lead-time alerts ([ORDER], [WATCH], [OK]) using Python stdlib only. Upgrade to Inventory Reorder Plan Pro for sales-history velocity rollups, MOQ bumps, case-pack rounding, and supplier-grouped draft POs."
license: MIT
---

# Inventory Reorder Plan Lite — Free Offline Stockout Preview

Zero-credential, Python-stdlib-only starter checker from **Autospark Labs**. Reads a local SKU CSV, computes available inventory (`on_hand - allocated`) and days of cover, and flags `[ORDER]`, `[WATCH]`, or `[OK]` against each SKU's lead time (`0 = HEALTHY`, `1 = REORDER_NEEDED`).

## Quick Run (Zero Credentials, Offline)

```bash
python3 scripts/inventory_reorder_lite.py --items samples/sample_items.csv
```

## What Inventory Reorder Plan Pro Adds

Inventory Reorder Plan Lite computes basic days-of-cover alerts from `daily_usage`. The full **Inventory Reorder Plan Pro** pack adds:

1. **Sales-History Velocity Rollups:** Automatically derives run rate from `sales.csv` when `daily_usage` is blank.
2. **Exact MOQ & Case-Pack Rounding:** Applies minimum order quantity floors and supplier case-pack multiples automatically.
3. **Supplier-Grouped Draft POs (`plan.md`) + Excel-Safe CSV:** Ready-to-approve purchase order summaries grouped by vendor with unit cost rollups.
4. **Zero-Demand & Non-Finite Input Guards:** Prevents bad rows or dead SKUs from triggering phantom POs.

Get **Inventory Reorder Plan Pro** (code `LAUNCH20` for 20% off the first 25 copies):
https://autosparklabs.gumroad.com/l/inventory-reorder-plan

## Safety Guardrails
- Strictly read-only and offline. Never connects to Shopify or ERP admins and never places live supplier orders.
- All bundled sample rows are synthetic.
