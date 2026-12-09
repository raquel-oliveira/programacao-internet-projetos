from django.urls import path
from . import views


urlpatterns = [
    path("", views.login, name="login"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("cadastro-confirmacao/",views.cadastro_confirmacao,name="cadastro_confirmacao"),
    path("resumo/", views.resumo, name="resumo"),
    path("gastos/", views.gastos, name="gastos"),
    path("categorias/", views.categorias, name="categorias"),
    path("relatorios/", views.relatorios, name="relatorios"),
    path("receitas/", views.receitas, name="receitas"),
    

    # API de categorias
    path(
        "api/categorias/",
        views.api_categorias,
        name="api_categorias",
    ),
    path(
        "api/categorias/<int:pk>/",
        views.api_categoria_detalhe,
        name="api_categoria_detalhe",
    ),

    # API de gastos
    path(
        "api/gastos/",
        views.api_gastos,
        name="api_gastos",
    ),
    path(
        "api/gastos/<int:pk>/",
        views.api_gasto_detalhe,
        name="api_gasto_detalhe",
    ),
    # API de receitas
    path(
        "api/receitas/",
        views.api_receitas,
        name="api_receitas",
    ),
    path(
        "api/receitas/<int:pk>/",
        views.api_receita_detalhe,
        name="api_receita_detalhe",
    ),
path('sair/', views.sair, name='logout'),
]