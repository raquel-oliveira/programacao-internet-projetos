
from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tarefas, name='lista_tarefas'),
    path('nova/', views.nova_tarefa, name='nova_tarefa'),
    path('editar/<int:id>/', views.editar_tarefa, name='editar_tarefa'),
    path('excluir/<int:id>/', views.excluir_tarefa, name='excluir_tarefa'),

    path('clientes/', views.lista_clientes, name='lista_clientes'),
    path('clientes/novo/', views.novo_cliente, name='novo_cliente'),
    path('clientes/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('clientes/excluir/<int:id>/', views.excluir_cliente, name='excluir_cliente'),
    path('categorias/', views.lista_categorias, name='lista_categorias'),
path('categorias/nova/', views.nova_categoria, name='nova_categoria'),
path('categorias/editar/<int:id>/', views.editar_categoria, name='editar_categoria'),
path('categorias/excluir/<int:id>/', views.excluir_categoria, name='excluir_categoria'),
path('cadastro/', views.cadastro, name='cadastro'),]
