-- Synthetic demo: intentionally insecure (missing RLS).
CREATE TABLE public.subscriptions (
  id uuid primary key,
  plan text not null,
  credits integer not null default 0
);

-- Deliberately no ENABLE ROW LEVEL SECURITY and no restrictive policy.
CREATE POLICY subscriptions_update_anyone ON public.subscriptions
  FOR UPDATE USING (true)
  WITH CHECK (true);
