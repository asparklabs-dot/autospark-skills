# Autospark Labs — Free AI Agent Skills

Offline-first, zero-credential AI agent skills (`agentskills.io` `SKILL.md` format) compatible with **Antigravity, Claude Code, Cursor, Codex CLI, Hermes, and OpenClaw**.

## Available Free Lite Skills

| Skill | Category | What It Checks (Free Lite) | Full Pro Pack |
| :--- | :--- | :--- | :--- |
| **[`lab-check-lite`](./skills/lab-check-lite/SKILL.md)** | Pre-Deploy Security (Supabase + Stripe) | Offline SQL check for public tables missing `ENABLE ROW LEVEL SECURITY` (`SHIP` / `BLOCK`) | **[Lab-Check Pro ($29)](https://autosparklabs.gumroad.com/l/lab-check)** *(code `LAUNCH20`)* |
| **[`warranty-claim-packet-lite`](./skills/warranty-claim-packet-lite/SKILL.md)** | Trades Ops (HVAC / Plumbing / Electrical) | Offline CSV check for missing warranty docs, invalid dates/amounts & duplicates (`READY` / `WARN` / `BLOCK`) | **[Warranty Claim Packet Pro ($39)](https://autosparklabs.gumroad.com/l/warranty-claim-packet)** *(code `LAUNCH20`)* |
| **[`freight-invoice-audit-lite`](./skills/freight-invoice-audit-lite/SKILL.md)** | Logistics & AP Audit (3PLs / Brokers) | Offline invoice vs rate-card check for unknown rate IDs, duplicates & base-rate mismatches (`MATCH` / `FLAG`) | **[Freight Invoice Audit Pro ($49)](https://autosparklabs.gumroad.com/l/freight-invoice-audit)** *(code `LAUNCH20`)* |
| **[`inventory-reorder-plan-lite`](./skills/inventory-reorder-plan-lite/SKILL.md)** | Retail & E-Commerce Ops (Shopify / SMB) | Offline days-of-cover stockout preview (`ORDER` / `WATCH` / `OK`) against lead times | **[Inventory Reorder Plan Pro ($29)](https://autosparklabs.gumroad.com/l/inventory-reorder-plan)** *(code `LAUNCH20`)* |

> **Launch Promo:** Use code **`LAUNCH20`** on Gumroad for **20% off** any Pro pack (first 25 buyers across the catalog).

## Install

```bash
npx skills add asparklabs-dot/autospark-skills
```

Or clone directly and run any Lite preview locally with Python 3.9+ (zero third-party dependencies, zero API keys):

```bash
python3 skills/lab-check-lite/scripts/lab_check_lite.py --repo skills/lab-check-lite/samples/demo_repo_flagged
python3 skills/warranty-claim-packet-lite/scripts/warranty_claim_lite.py --in skills/warranty-claim-packet-lite/samples/sample_claims.csv
python3 skills/freight-invoice-audit-lite/scripts/freight_audit_lite.py --invoices skills/freight-invoice-audit-lite/samples/invoices.csv --rate-card skills/freight-invoice-audit-lite/samples/rate_card.csv
python3 skills/inventory-reorder-plan-lite/scripts/inventory_reorder_lite.py --items skills/inventory-reorder-plan-lite/samples/sample_items.csv
```

## Machine-Readable Index
AI agents can read [`llms.txt`](./llms.txt) for a compact catalog of all Autospark Labs skills and links.

## Contact
Built by **Autospark Labs** · Contact: `asparklabs@gmail.com` · Storefront: https://autosparklabs.gumroad.com
