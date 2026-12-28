# Autospark Labs — Offline, Zero-Credential AI Agent Skills

**Autospark Labs** builds deterministic, offline-first AI agent skills (`agentskills.io` `SKILL.md` format) and Python 3.9+ standard-library CLIs for pre-deploy security, billing ops, logistics AP, trades administration, and Web3 smart-contract safety. Every tool runs locally with zero API keys, zero cloud uploads, and zero monthly subscriptions across **Antigravity, Claude Code, Cursor, Codex CLI, Hermes, and OpenClaw**.

> **Catalog & Pricing:** See [`pricing.md`](./pricing.md) · **Machine-Readable Index:** [`llms.txt`](./llms.txt) · **Storefront:** https://autosparklabs.gumroad.com  
> **Launch Promo:** Use code **`LAUNCH20`** on Gumroad for **20% off** any Pro or Team pack (first 25 buyers).  
> **Last updated:** 2026-12-28

---

## Available Free Lite Skills (6 Standalone Offline Previews)

| Free Lite Skill | Target Workflow | What Free Lite Checks | Full Pro Pack (One-Time) |
| :--- | :--- | :--- | :--- |
| **[`lab-check-lite`](./skills/lab-check-lite/SKILL.md)** | Supabase + Stripe SaaS Pre-Deploy Security | Public Postgres tables missing `ENABLE ROW LEVEL SECURITY` (`SHIP` / `BLOCK`) | **[Lab-Check Pro ($29)](https://autosparklabs.gumroad.com/l/lab-check)** |
| **[`chain-check-lite`](./skills/chain-check-lite/SKILL.md)** | Web3 Smart Contract Security (EVM+Arc, Sui Move, Solana) | 1 signature check per chain (`tx.origin`, `tx_context::sender()` auth, `init_if_needed`) | **[Chain-Check Pro ($69)](https://autosparklabs.gumroad.com/l/chain-check)** |
| **[`saas-dunning-recovery-lite`](./skills/saas-dunning-recovery-lite/SKILL.md)** | Stripe Failed-Payment Recovery | Validates exported Stripe failed-invoice & customer CSVs offline | **[SaaS Dunning Recovery Pro ($29)](https://autosparklabs.gumroad.com/l/saas-dunning-recovery)** |
| **[`freight-invoice-audit-lite`](./skills/freight-invoice-audit-lite/SKILL.md)** | 3PL & Logistics AP Invoice Audit | Unknown `rate_id`, duplicate shipment/PRO lines & base-rate mismatches (`MATCH` / `FLAG`) | **[Freight Invoice Audit Pro ($49)](https://autosparklabs.gumroad.com/l/freight-invoice-audit)** |
| **[`warranty-claim-packet-lite`](./skills/warranty-claim-packet-lite/SKILL.md)** | HVAC, Plumbing & Electrical Warranty Ops | Missing core docs, invalid dates/amounts & duplicate claim IDs (`READY` / `WARN` / `BLOCK`) | **[Warranty Claim Packet Pro ($39)](https://autosparklabs.gumroad.com/l/warranty-claim-packet)** |
| **[`inventory-reorder-plan-lite`](./skills/inventory-reorder-plan-lite/SKILL.md)** | Shopify & Retail SKU Replenishment | Days-of-cover stockout preview (`ORDER` / `WATCH` / `OK`) vs. lead time | **[Inventory Reorder Plan Pro ($29)](https://autosparklabs.gumroad.com/l/inventory-reorder-plan)** |

---

## How to Install and Run Locally in 30 Seconds

Install all 6 Free Lite skills directly into your coding agent via `skills.sh`:

```bash
npx skills add asparklabs-dot/autospark-skills
```

Or clone the repository and run any Lite checker directly with Python 3.9+ (zero `pip install`, zero credentials):

```bash
python3 skills/lab-check-lite/scripts/lab_check_lite.py --repo skills/lab-check-lite/samples/demo_repo_flagged
python3 skills/chain-check-lite/chain_check_lite.py --repo skills/chain-check-lite/samples/demo_vulnerable
python3 skills/saas-dunning-recovery-lite/demo_lite_check.py
python3 skills/freight-invoice-audit-lite/scripts/freight_audit_lite.py --invoices skills/freight-invoice-audit-lite/samples/invoices.csv --rate-card skills/freight-invoice-audit-lite/samples/rate_card.csv
python3 skills/warranty-claim-packet-lite/scripts/warranty_claim_lite.py --in skills/warranty-claim-packet-lite/samples/sample_claims.csv
python3 skills/inventory-reorder-plan-lite/scripts/inventory_reorder_lite.py --items skills/inventory-reorder-plan-lite/samples/sample_items.csv
```

---

## How Do Offline Skills Compare to Credentialed Cloud SaaS?

| Dimension | Autospark Labs Offline Skills | Typical Cloud SaaS / API Plugins |
| :--- | :--- | :--- |
| **Credentials Required** | Zero (no Stripe keys, DB passwords, carrier logins, or RPC secrets) | OAuth tokens, read/write API keys, or dealer portal credentials |
| **Pricing Model** | $0 Free Lite; $29–$69 one-time Pro purchase | $49–$250+/month recurring subscriptions |
| **Execution Mode** | Strictly read-only, local Python 3.9+ stdlib, deterministic exit codes | Cloud-hosted webhooks or black-box prompt wrappers |
| **Data Privacy** | Source code and CSVs never leave your laptop or CI runner | Customer rows, invoices, or repositories uploaded to third-party servers |
| **Agent Portability** | Open `SKILL.md` standard (6+ coding agents + GitHub Actions CI) | Vendor-locked extensions |

---

## Frequently Asked Questions

### How do I audit Supabase RLS and Stripe webhooks offline without sharing API keys?
Run `lab-check-lite` locally against your repository's `.sql` migrations (`python3 skills/lab-check-lite/scripts/lab_check_lite.py --repo .`) to detect public tables missing `ENABLE ROW LEVEL SECURITY`. Upgrade to **Lab-Check Pro** to audit client-side paywall bypasses (`profiles`/`subscriptions` `UPDATE` leaks), views missing `security_invoker = true`, `req.json()` parsed before Stripe HMAC verification, missing `event.id` idempotency guards, and `NEXT_PUBLIC_` secret leaks with deterministic CI exit codes (`0 = SHIP`, `1 = FIX`, `2 = BLOCK`).

### How do I check Solidity, Sui Move, and Solana Anchor contracts before deploying?
Run `chain-check-lite` locally (`python3 skills/chain-check-lite/chain_check_lite.py --repo .`) with zero RPC connections or private keys. **Chain-Check Pro** expands coverage to 26 static rules across EVM/Circle Arc (reentrancy, stale Chainlink oracles, Arc 18-vs-6 USDC decimals traps), Sui Move (`AdminCap`/`UpgradeCap` transfers, shared-object auth), Solana Anchor (missing `Signer<'info>`, PDA `bump` gaps, `init_if_needed`), and redacted Web3 secret scanning.

### Do any Autospark Labs tools modify code, send emails, or move funds automatically?
No. Every Autospark Labs skill is strictly read-only and human-in-the-loop. Output is limited to Markdown audit reports, Excel-safe CSVs (with formula-injection escaping), and draft packets or copy-paste patches that a human reviews before acting.

### What is the refund policy on Gumroad Pro and Team packs?
Every paid pack includes a **30-day no-questions-asked refund** by emailing `asparklabs@gmail.com`.

---

## Open-Source Agent Safety Research
- **[ClearLane (Agent Driver's License / ADL)](https://github.com/asparklabs-dot/clearlane-adl):** Offline 53-scenario financial safety exam, `PolicyKernelV3`, and onchain `ADLLicenseGate` deployed on Circle Arc Testnet (`5042002`).

## Contact
Built by **Autospark Labs** · Email: `asparklabs@gmail.com` · GitHub: https://github.com/asparklabs-dot · Storefront: https://autosparklabs.gumroad.com
