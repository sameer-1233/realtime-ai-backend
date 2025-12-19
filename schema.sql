create table sessions (
  id uuid primary key,
  user_id text,
  start_time timestamp,
  end_time timestamp,
  summary text,
  duration_seconds integer
);

create table session_events (
  id bigint generated always as identity primary key,
  session_id uuid references sessions(id),
  event_type text,
  content text,
  created_at timestamp default now()
);
