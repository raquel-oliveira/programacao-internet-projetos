from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_eventos, name='lista_eventos'),
    path('evento/novo/', views.criar_evento, name='criar_evento'),
    path('evento/<int:evento_id>/editar/', views.editar_evento, name='editar_evento'),
    path('evento/<int:evento_id>/excluir/', views.excluir_evento, name='excluir_evento'),
    path('evento/<int:evento_id>/', views.mapa_cadeiras, name='mapa_cadeiras'),
    path('reservar/<int:cadeira_id>/', views.reservar_cadeira, name='reservar_cadeira'),
    path('cancelar/<int:cadeira_id>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('cadastro/', views.cadastro_usuario, name='cadastro'),
    path('login/', views.login_usuario, name='login'),
    path('logout/', views.logout_usuario, name='logout'),
]