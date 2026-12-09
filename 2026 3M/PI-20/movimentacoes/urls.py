from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_movimentacoes, name='listar_movimentacoes'),
    path('registrar/', views.registrar_movimentacao, name='registrar_movimentacao'),
]