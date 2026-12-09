
from django.urls import path
from . import views

urlpatterns = [

    # ==========================================
    # LOGIN E LOGOUT
    # ==========================================

    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    # ==========================================
    # CADASTRO DE PACIENTES
    # ==========================================

    path(
        'cadastro/',
        views.cadastro,
        name='cadastro'
    ),

    # ==========================================
    # ÁREA ADMINISTRATIVA
    # ==========================================

    path(
        'pacientes/',
        views.listar_pacientes,
        name='listar_pacientes'
    ),

    path(
        'solicitacoes/',
        views.solicitacoes_consultas,
        name='solicitacoes_consultas'
    ),

    path(
        'confirmar-consulta/<int:consulta_id>/',
        views.confirmar_consulta,
        name='confirmar_consulta'
    ),

    path(
        'consultas-agendadas/',
        views.consultas_agendadas,
        name='consultas_agendadas'
    ),

    path(
        'cancelar-consulta-funcionario/<int:consulta_id>/',
        views.cancelar_consulta_funcionario,
        name='cancelar_consulta_funcionario'
    ),

    path(
        'consultas-canceladas/',
        views.consultas_canceladas,
        name='consultas_canceladas'
    ),

    # ==========================================
    # ÁREA DO PACIENTE
    # ==========================================

    path(
        'area-paciente/',
        views.area_paciente,
        name='area_paciente'
    ),

    path(
        'minhas-consultas/',
        views.minhas_consultas,
        name='minhas_consultas'
    ),

    path(
        'agendar-consulta/',
        views.agendar_consulta,
        name='agendar_consulta'
    ),

    path(
        'cancelar-consulta/<int:consulta_id>/',
        views.cancelar_consulta,
        name='cancelar_consulta'
    ),

]
