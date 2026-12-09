
from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.usuarios, name="login"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("painel/", views.painel, name="painel"),

    path("materias/adicionar/", views.materia_adicionar, name="materia_adicionar"),
    path("materias/<int:pk>/editar/", views.materia_editar, name="materia_editar"),
    path("materias/<int:pk>/excluir/", views.materia_excluir, name="materia_excluir"),

    path("tarefas/adicionar/", views.tarefa_adicionar, name="tarefa_adicionar"),
    path("tarefas/<int:pk>/editar/", views.tarefa_editar, name="tarefa_editar"),
    path("tarefas/<int:pk>/excluir/", views.tarefa_excluir, name="tarefa_excluir"),

    path("cronometro/salvar/", views.sessao_adicionar, name="sessao_adicionar"),

    # Sair da conta
    path("sair/", LogoutView.as_view(next_page="login"), name="logout"),
]
