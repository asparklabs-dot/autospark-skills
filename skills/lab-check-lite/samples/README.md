# Synthetic samples

These repos are fabricated for the free evaluation sample. They contain no
real credentials, customer data, or company information.

- `demo_repo_clean/` is shaped to pass the skill's checks (RLS enabled,
  restrictive policy, no secret literals).
- `demo_repo_flagged/` is shaped to be blocked (public table with RLS
  disabled and a permissive update policy), so you can see the gate fire.
