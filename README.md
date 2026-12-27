# Autospark Labs — Free AI Agent Skills

Offline-first, zero-credential AI agent skills (`agentskills.io` `SKILL.md` format) compatible with **Antigravity, Claude Code, Cursor, Codex CLI, Hermes, and OpenClaw**.

## Available Free Lite Skills

| Skill | Category | What It Checks (Free Lite) | Full Pro Pack |
| :--- | :--- | :--- | :--- |
| **[`lab-check-lite`](./skills/lab-check-lite/SKILL.md)** | Pre-Deploy Security (Supabase + Stripe) | Offline SQL check for public tables missing `ENABLE ROW LEVEL SECURITY` (`SHIP` / `BLOCK`) + synthetic clean/flagged fixtures | **[Lab-Check Pro on Gumroad](https://autosparklabs.gumroad.com/l/lab-check)** *(code `LAUNCH20` for 20% off first 25)* |

## Install

```bash
npx skills add asparklabs-dot/autospark-skills
```

Or clone directly and run locally with Python 3.9+ (zero third-party dependencies):

```bash
python3 skills/lab-check-lite/scripts/lab_check_lite.py --repo skills/lab-check-lite/samples/demo_repo_flagged
python3 skills/lab-check-lite/scripts/lab_check_lite.py --repo skills/lab-check-lite/samples/demo_repo_clean
```

## Machine-Readable Index
AI agents can read [`llms.txt`](./llms.txt) for a compact catalog of all Autospark Labs skills and links.

## Contact
Built by **Autospark Labs** · Contact: `asparklabs@gmail.com` · Storefront: https://autosparklabs.gumroad.com
