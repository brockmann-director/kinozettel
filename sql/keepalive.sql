-- Heartbeat für den Keepalive (einmal im Supabase-SQL-Editor ausführen).
-- Echte Schreibaktivität, damit Supabase das Gratis-Projekt nicht pausiert.
create table if not exists public.kz_heartbeat (
  id int primary key default 1,
  pinged_at timestamptz not null default now(),
  constraint kz_heartbeat_one_row check (id = 1)
);
alter table public.kz_heartbeat enable row level security;  -- keine direkten Zugriffe

create or replace function public.kz_ping()
returns timestamptz
language sql
security definer
set search_path = public
as $$
  insert into public.kz_heartbeat (id, pinged_at) values (1, now())
  on conflict (id) do update set pinged_at = excluded.pinged_at
  returning pinged_at;
$$;

revoke all on function public.kz_ping() from public;
grant execute on function public.kz_ping() to anon;
