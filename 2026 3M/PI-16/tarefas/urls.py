
from django.urls import path
from . import views

urlpatterns = [

    path('', views.tarefas, name='tarefas'),

    path('agendar/', views.agendar, name='agendar'),

    path('sucesso/', views.sucesso, name='sucesso'),

    path(
        'minhas-reservas/',
        views.minhas_reservas,
        name='minhas_reservas'
    ),

    path(
        'gerenciar-agendamentos/',
        views.lista_agendamentos,
        name='lista_agendamentos'
    ),

    path(
        'editar-agendamento/<int:id>/',
        views.editar_agendamento,
        name='editar_agendamento'
    ),

    path(
        'excluir-agendamento/<int:id>/',
        views.excluir_agendamento,
        name='excluir_agendamento'
    ),

]
