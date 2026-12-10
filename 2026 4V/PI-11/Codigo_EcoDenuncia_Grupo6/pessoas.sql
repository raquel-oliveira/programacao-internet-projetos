-- Rode este arquivo no Supabase: SQL Editor > New query > colar tudo > Run

-- 1. Tabela com os dados pessoais (privada)
create table if not exists public.pessoas (
  id         bigint generated always as identity primary key,
  cpf        text not null unique check (cpf ~ '^[0-9]{11}$'),
  nome       text not null check (char_length(nome) between 3 and 100),
  celular    text not null check (celular ~ '^[0-9]{11}$'),
  created_at timestamptz not null default now()
);

-- RLS ligado e sem nenhuma regra = o site não consegue ler nem alterar
alter table public.pessoas enable row level security;
revoke all on public.pessoas from anon, authenticated;

-- 2. Cada denúncia aponta para uma pessoa (as antigas ficam sem pessoa)
alter table public.reports
  add column if not exists pessoa_id bigint references public.pessoas(id);

-- O site só pode alterar o status, para ninguém trocar o dono de uma denúncia
revoke update on public.reports from anon, authenticated;
grant update (status) on public.reports to anon, authenticated;

-- 3. Função que o site usa para registrar a denúncia
create or replace function public.criar_denuncia(
  p_nome text, p_cpf text, p_celular text, p_denuncia jsonb
)
returns void
language plpgsql
security definer          -- a função pode gravar na tabela privada
set search_path = ''
as $$
declare
  v_pessoa_id bigint;
begin
  -- Se o CPF já existe, não cadastra de novo nem troca os dados
  insert into public.pessoas (cpf, nome, celular)
  values (p_cpf, trim(p_nome), p_celular)
  on conflict (cpf) do nothing;

  select id into v_pessoa_id from public.pessoas where cpf = p_cpf;

  insert into public.reports (
    title, category, location, neighborhood, date_observed,
    description, latitude, longitude, photo_url, status, pessoa_id
  )
  select
    d.title, d.category, d.location, d.neighborhood, d.date_observed,
    d.description, d.latitude, d.longitude, d.photo_url, 'Recebida', v_pessoa_id
  from jsonb_populate_record(null::public.reports, p_denuncia) as d;
end;
$$;

grant execute on function public.criar_denuncia(text, text, text, jsonb) to anon, authenticated;

-- 4. Consulta pronta para você: denúncias junto com quem enviou
create or replace view public.denuncias_com_pessoas
with (security_invoker = true) as
select r.id as denuncia_id, r.created_at, r.title, r.neighborhood, r.status,
       p.nome, p.cpf, p.celular
from public.reports r
left join public.pessoas p on p.id = r.pessoa_id;

revoke all on public.denuncias_com_pessoas from anon, authenticated;

-- Avisa a API do Supabase que o banco mudou
notify pgrst, 'reload schema';
