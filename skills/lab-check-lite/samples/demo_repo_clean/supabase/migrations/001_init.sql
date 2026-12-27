-- Synthetic demo: RLS enabled on every public table.
CREATE TABLE public.profiles (
  id uuid primary key,
  plan text not null default 'free'
);

ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;

CREATE POLICY profiles_read_own ON public.profiles
  FOR SELECT USING (auth.uid() = id);
