---
name: chain-check-lite
description: "Free offline 3-chain smart contract security starter check for EVM/Solidity, Sui Move, and Solana Anchor repos. Flags tx.origin/selfdestruct, raw tx_context::sender() auth checks, and Anchor init_if_needed with Python stdlib only and zero RPC keys. Upgrade to Chain-Check Pro for all 26 EVM/Arc, Sui Move, Solana, and Web3 secret-redaction checks plus GitHub Actions CI."
license: MIT
---

# Chain-Check Lite — Free Offline 3-Chain Pre-Deploy Preview

**Chain-Check Lite** is a zero-RPC, Python-stdlib-only static starter check from **Autospark Labs** covering Solidity (`.sol`), Sui Move (`.move`), and Solana Anchor (`.rs`) repositories with deterministic exit codes (`0 = SHIP`, `2 = BLOCK`).

## Quick Run (Zero RPC Keys, Offline)

```bash
python3 chain_check_lite.py --repo samples/demo_vulnerable  # exits 2 (BLOCK)
python3 chain_check_lite.py --repo samples/demo_clean       # exits 0 (SHIP)
```

## What Chain-Check Pro Adds ($69 USD / $93 CAD)

Chain-Check Lite runs 1 signature check per chain. **Chain-Check Pro** adds all **26 deterministic rules** across 4 offline scanners:

1. **EVM / Solidity + Circle Arc (9 rules):** CEI/reentrancy, Chainlink `latestRoundData()` staleness/zero-price checks, DEX spot-price oracle abuse, `tx.origin`, unprotected UUPS / `_disableInitializers()`, arbitrary `delegatecall`, push-payment loops, zero-slippage swaps, and Arc 18-vs-6 native/ERC-20 USDC decimals traps.
2. **Sui Move (8 rules):** `tx_context::sender()` auth anti-patterns, leaked/public `AdminCap`/`UpgradeCap` transfers, unprotected shared-object mutations, unsafe `public` randomness, and coin/balance conservation gaps.
3. **Solana Anchor / Rust (9 rules):** Missing `Signer<'info>`, unvalidated `UncheckedAccount`/`AccountInfo` missing `/// CHECK:`, PDA `seeds` missing canonical `bump`, `init_if_needed`, unchecked arithmetic and narrowing `as` casts, arbitrary CPI, duplicate mutable accounts, and `unsafe` blocks.
4. **Web3 Secret Redaction + CI Gate:** Redacted scan for private keys, mnemonics, Solana keypair arrays, and RPC secrets, plus `CHAIN_CHECK_REPORT.md`, `findings.json`, Excel-safe `findings.csv`, and GitHub Actions CI (`13/13` unit tests passing; dogfood-verified `SHIP` on ClearLane `ADLLicenseGate.sol`).

Get **Chain-Check Pro** (code `LAUNCH20` for 20% off the first 25 copies):
https://autosparklabs.gumroad.com/l/chain-check

## Safety Guardrails
- Strictly read-only and offline. Never touches private keys, never connects to RPC endpoints, and never modifies source files.
- Static pre-deploy security gate; does not replace a formal third-party smart-contract audit.
