#!/usr/bin/env python3
"""Lab-Check Lite — Read-Only Offline Preview (Autospark Labs).

Checks SQL migration files for public tables created without ENABLE ROW LEVEL SECURITY.
Strictly offline, read-only, Python 3.9+ stdlib only, zero credentials.

Exit codes:
  0 = SHIP (no missing-RLS tables detected in scanned SQL files)
  2 = BLOCK (one or more public tables missing ENABLE ROW LEVEL SECURITY)

Full Pro bundle (all 3 scanners: RLS + paywall bypasses + unsafe views + SECURITY DEFINER
+ Stripe/Lemon Squeezy webhook HMAC/raw-body/idempotency + redacted secret scan + copy-paste
patches + GitHub Actions CI gate):
  https://autosparklabs.gumroad.com/l/lab-check
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CREATE_TABLE_RE = re.compile(
    r'create\s+table\s+(?:if\s+not\s+exists\s+)?(?:public\.)?"?([a-zA-Z_][a-zA-Z0-9_]*)"?',
    re.I,
)
ENABLE_RLS_RE = re.compile(
    r'alter\s+table\s+(?:only\s+)?(?:if\s+exists\s+)?(?:public\.)?"?([a-zA-Z_][a-zA-Z0-9_]*)"?\s+enable\s+row\s+level\s+security',
    re.I,
)


def scan_repo(repo_dir: Path) -> tuple[int, list[tuple[str, str]]]:
    sql_files = sorted(
        p for p in repo_dir.rglob("*.sql")
        if not any(part in {".git", "node_modules", ".venv", "__pycache__"} for part in p.parts)
    )
    if not sql_files:
        return 0, []

    created: dict[str, str] = {}
    rls_enabled: set[str] = set()
    for sql_file in sql_files:
        text = sql_file.read_text(encoding="utf-8", errors="replace")
        rel = str(sql_file.relative_to(repo_dir))
        for m in CREATE_TABLE_RE.finditer(text):
            created.setdefault(m.group(1).lower(), rel)
        for m in ENABLE_RLS_RE.finditer(text):
            rls_enabled.add(m.group(1).lower())

    missing = [(tbl, src) for tbl, src in sorted(created.items()) if tbl not in rls_enabled]
    return len(sql_files), missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lab-Check Lite: offline Supabase missing-RLS preview scanner.")
    parser.add_argument("--repo", required=True, help="Target repository directory to scan (read-only)")
    args = parser.parse_args(argv)

    repo_dir = Path(args.repo).resolve()
    if not repo_dir.is_dir():
        print(f"Error: repo directory not found: {repo_dir}", file=sys.stderr)
        return 2

    sql_count, missing = scan_repo(repo_dir)
    if sql_count == 0:
        print("[UNVERIFIED] No .sql migration files found. Export schema via: supabase db dump --schema public")
        print("Verdict: UNVERIFIED (Lite checks SQL missing-RLS only)")
        return 0

    if missing:
        for tbl, src in missing:
            print(f"[BLOCK] Missing ENABLE ROW LEVEL SECURITY on table '{tbl}' ({src})")
        print(f"\nVerdict: BLOCK ({len(missing)} table(s) missing RLS across {sql_count} SQL file(s))")
        print("Upgrade to Lab-Check Pro for paywall-bypass, Stripe webhook & secret scanners + patches:")
        print("  https://autosparklabs.gumroad.com/l/lab-check (code LAUNCH20 for 20% off first 25)")
        return 2

    print(f"[PASS] All tables across {sql_count} SQL file(s) enable Row Level Security.")
    print("Verdict: SHIP (Lite missing-RLS check only — run Lab-Check Pro for full RLS, webhook & secret coverage)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
