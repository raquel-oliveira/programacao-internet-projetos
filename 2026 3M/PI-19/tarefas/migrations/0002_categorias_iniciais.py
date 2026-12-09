from django.db import migrations

CATEGORIAS = [
    ("Estudo", "Estudos, cursos e leituras"),
    ("Trabalho", "Atividades profissionais e projetos"),
    ("Pessoal", "Assuntos pessoais"),
    ("Configuracao", "Configuracao de ambiente e ferramentas"),
]


def criar_categorias(apps, schema_editor):
    Categoria = apps.get_model("tarefas", "Categoria")
    for nome, descricao in CATEGORIAS:
        Categoria.objects.get_or_create(nome=nome, defaults={"descricao": descricao})


def remover_categorias(apps, schema_editor):
    Categoria = apps.get_model("tarefas", "Categoria")
    Categoria.objects.filter(nome__in=[n for n, _ in CATEGORIAS], tarefas__isnull=True).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("tarefas", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(criar_categorias, remover_categorias),
    ]
