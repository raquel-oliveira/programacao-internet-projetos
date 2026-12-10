from django.urls import path
from . import views

urlpatterns = [
    path('solicitacao/', views.criarSolicitacao, name='criar_solicitacao'),
    path('solicitacao/<int:id>/remover/', views.removerSolicitacao, name='remover_solicitacao'),
    path('solicitacao/<int:id>/editar/', views.editarSolicitacao, name='editar_solicitacao'),
    path('adicionarMaquina/', views.adicionarMaquina, name='adicionar_maquina'),
    path('maquinas/', views.verMaquinas, name='ver_maquinas'),
    path('maquinas/<int:id>/remover/', views.removerMaquina, name='remover_maquina'),
    path('maquinas/<int:id>/editar/', views.editarMaquina, name='editar_maquina'),
    path('manutencao/', views.verManutencoes, name='ver_manutencoes'),
    path('manutencao/registrar', views.registrarManutencao, name='registrar_manutencao'),
    path('manutencao/<int:id>/remover', views.removerManutencao, name='remover_manutencoes'),
    path('manutencao/<int:id>/editar/', views.editarManutencao, name='editar_manutencoes'),
]