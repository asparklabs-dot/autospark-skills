#!/usr/bin/env python3
"""Warranty Claim Packet Lite — Free Offline Completeness Preview (Autospark Labs)."""

import argparse
import csv
from datetime import date
from pathlib import Path
import sys

CORE_DOCS = {"proof_of_purchase", "install_report", "serial_registration", "photos"}


def check_claims(csv_path: Path) -> int:
    if not csv_path.is_file():
        print(f"ERROR: file not found: {csv_path}", file=sys.stderr)
        return 2

    seen_ids: set[str] = set()
    ready = warn = block = 0

    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row_num, row in enumerate(reader, start=2):
            cid = (row.get("claim_id") or f"ROW-{row_num}").strip()
            blocks: list[str] = []
            warns: list[str] = []

            if cid in seen_ids:
                blocks.append("duplicate claim_id")
            seen_ids.add(cid)

            raw_date = (row.get("install_date") or "").strip()
            try:
                date.fromisoformat(raw_date)
            except ValueError:
                blocks.append(f"invalid install_date '{raw_date}'")

            raw_amt = (row.get("amount_claimed") or "").strip()
            try:
                amt = float(raw_amt)
                if not (amt > 0):
                    blocks.append(f"non-positive amount '{raw_amt}'")
            except ValueError:
                blocks.append(f"invalid amount '{raw_amt}'")

            docs = {d.strip() for d in (row.get("docs_held") or "").split(";") if d.strip()}
            missing = sorted(CORE_DOCS - docs)
            if missing:
                warns.append("missing docs: " + ", ".join(missing))

            if blocks:
                block += 1
                print(f"[BLOCK] {cid}: {'; '.join(blocks + warns)}")
            elif warns:
                warn += 1
                print(f"[WARN]  {cid}: {'; '.join(warns)}")
            else:
                ready += 1
                print(f"[READY] {cid}: core checks passed")

    print(f"\nSummary: READY={ready} | WARN={warn} | BLOCK={block}")
    print("Upgrade to Pro for manufacturer matrices, Excel-safe review.csv & packet.md:")
    print("https://autosparklabs.gumroad.com/l/warranty-claim-packet (code LAUNCH20)")
    return 2 if block else (1 if warn else 0)


def main() -> int:
    parser = argparse.ArgumentParser(description="Warranty Claim Packet Lite (offline preview)")
    parser.add_argument("--in", dest="csv_in", required=True, help="Path to claims CSV")
    args = parser.parse_args()
    return check_claims(Path(args.csv_in))


if __name__ == "__main__":
    raise SystemExit(main())
