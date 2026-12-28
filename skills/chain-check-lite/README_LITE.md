# Chain-Check Lite (Free Offline Preview)

Starter 3-chain static check from **Autospark Labs** (1 signature check per chain: EVM/Solidity, Sui Move, Solana Anchor). Zero RPC keys, zero network, Python 3.9+ stdlib only.

## Quick Run
```bash
python3 chain_check_lite.py --repo samples/demo_vulnerable  # exits 2 (BLOCK)
python3 chain_check_lite.py --repo samples/demo_clean       # exits 0 (SHIP)
```

## Upgrade to Chain-Check Pro ($69 USD / $93 CAD)
Full Pro adds all 26 deterministic static rules across EVM/Arc, Sui Move, Solana Rust, Web3 secret redaction, Excel-safe `findings.csv`, `CHAIN_CHECK_REPORT.md`, and GitHub Actions CI gate.
Use code `LAUNCH20` for 20% off the first 25 buyers:
https://autosparklabs.gumroad.com/l/chain-check
