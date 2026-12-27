---
name: lab-check-lite
description: "Free offline pre-deploy RLS preview check for Supabase + Stripe indie SaaS repos. Detects public Postgres tables missing Row Level Security with zero credentials and Python stdlib only. Upgrade to Lab-Check Pro for full paywall-bypass, webhook HMAC/idempotency, secret redaction, patches, and CI gate."
license: MIT
---

# Lab-Check Lite — Free Offline Pre-Deploy Preview

Zero-credential, Python-stdlib-only starter check from **Autospark Labs**. Scans local `.sql` migrations for `public` tables created without `ENABLE ROW LEVEL SECURITY` and returns a deterministic exit code (`0 = SHIP`, `2 = BLOCK`).

## Quick Run (Zero Credentials, Offline)

```bash
python3 scripts/lab_check_lite.py --repo .
```

Try it on the bundled synthetic fixtures:

```bash
python3 scripts/lab_check_lite.py --repo samples/demo_repo_flagged  # exits 2 (BLOCK)
python3 scripts/lab_check_lite.py --repo samples/demo_repo_clean    # exits 0 (SHIP)
```

## What Lab-Check Pro Adds

Lab-Check Lite checks only missing `ENABLE ROW LEVEL SECURITY` statements. The full **Lab-Check Pro** pack adds:

1. **Full Supabase RLS Audit:** permissive `USING (true)` writes, client-side paywall bypasses (`profiles`/`subscriptions` `UPDATE` leaks), views missing `security_invoker = true`, `SECURITY DEFINER` missing `search_path`, and `GRANT ALL ... TO anon`.
2. **Stripe & Lemon Squeezy Webhook Audit:** `req.json()` parsed before HMAC verification, missing `constructEvent()` / `X-Signature` checks, missing `event.id` idempotency guards, and frontend plan-mutation leaks.
3. **Redacted Secret & Env Scan:** live keys (`sk_live_`, `whsec_`, `sbp_`, JWTs), `NEXT_PUBLIC_` / `VITE_` leaks, and tracked `.env` files.
4. **Copy-Paste Remediation Patches + GitHub Actions CI Gate (`.github/workflows/lab-check.yml`).**

Get **Lab-Check Pro** (code `LAUNCH20` for 20% off the first 25 copies):
https://autosparklabs.gumroad.com/l/lab-check

## Safety Guardrails
- Strictly read-only and offline. Never reads `.env` values, never asks for API keys, never modifies repositories.
- If no `.sql` files are committed locally, reports `UNVERIFIED` rather than a false pass.
