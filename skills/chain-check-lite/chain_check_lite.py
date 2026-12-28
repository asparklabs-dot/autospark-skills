#!/usr/bin/env python3
"""Chain-Check Lite — Free Offline 3-Chain Starter Preview (Autospark Labs)."""
import argparse, re, sys
from pathlib import Path

RULES = [
    (".sol", "EVM-LITE-01", re.compile(r"\btx\.origin\s*(?:==|!=)|\bselfdestruct\s*\("), "Unsafe tx.origin auth or selfdestruct"),
    (".move", "SUI-LITE-01", re.compile(r"assert!\s*\([^\n]*tx_context::sender\s*\("), "Raw tx_context::sender() auth check (prefer capability objects)"),
    (".rs", "SOL-LITE-01", re.compile(r"\binit_if_needed\b"), "Anchor init_if_needed reinitialization hazard"),
]

def main() -> int:
    ap = argparse.ArgumentParser(description="Chain-Check Lite (1 signature check per chain)")
    ap.add_argument("--repo", required=True)
    args = ap.parse_args()
    repo = Path(args.repo)
    if not repo.is_dir():
        print(f"ERROR: repo not found: {repo}", file=sys.stderr)
        return 3
    hits = 0
    for p in sorted(repo.rglob("*")):
        if not p.is_file(): continue
        for ext, rid, rx, msg in RULES:
            if p.suffix == ext:
                raw = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), p.read_text(encoding="utf-8", errors="ignore"), flags=re.DOTALL)
                for i, line in enumerate(raw.splitlines(), 1):
                    code = re.sub(r"//.*", "", line)
                    if rx.search(code):
                        hits += 1
                        print(f"[BLOCK] {rid} {p.relative_to(repo)}:{i} - {msg}")
    verdict = "BLOCK" if hits else "SHIP"
    print(f"\nVerdict: {verdict} ({hits} finding(s))")
    print("Upgrade to Chain-Check Pro for all 26 EVM/Sui/Solana/Secret checks + CI gate:")
    print("https://autosparklabs.gumroad.com/l/chain-check (code LAUNCH20)")
    return 2 if hits else 0

if __name__ == "__main__":
    raise SystemExit(main())
