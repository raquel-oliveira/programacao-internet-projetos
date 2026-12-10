-- Rode no Supabase (SQL Editor) depois do pessoas.sql

-- 1. Devolve só as denúncias de quem informar o CPF e o celular cadastrados
create or replace function public.minhas_denuncias(p_cpf text, p_celular text)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select coalesce(
    jsonb_agg(
      jsonb_build_object(
        'id', r.id,
        'title', r.title,
        'category', r.category,
        'location', r.location,
        'neighborhood', r.neighborhood,
        'description', r.description,
        'status', r.status,
        'photo_url', r.photo_url,
        'date_observed', r.date_observed,
        'created_at', r.created_at
      )
      order by r.created_at desc
    ),
    '[]'::jsonb
  )
  from public.reports r
  join public.pessoas p on p.id = r.pessoa_id
  where p.cpf = p_cpf and p.celular = p_celular;
$$;

-- 2. Exclui uma denúncia somente se ela for dessa pessoa
create or replace function public.excluir_minha_denuncia(
  p_cpf text, p_celular text, p_id text
)
returns boolean
language plpgsql
security definer
set search_path = ''
as $$
begin
  delete from public.reports r
  using public.pessoas p
  where r.pessoa_id = p.id
    and p.cpf = p_cpf
    and p.celular = p_celular
    and r.id::text = p_id;

  return found;   -- true se apagou alguma linha
end;
$$;

grant execute on function public.minhas_denuncias(text, text) to anon, authenticated;
grant execute on function public.excluir_minha_denuncia(text, text, text) to anon, authenticated;

-- Avisa a API do Supabase que o banco mudou
notify pgrst, 'reload schema';
