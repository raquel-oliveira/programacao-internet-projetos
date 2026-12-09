from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_materiais, name='listar_materiais'),
    path('cadastrar/', views.cadastrar_material, name='cadastrar_material'),
    path('editar/<int:id>/', views.editar_material, name='editar_material'),
    path('excluir/<int:id>/', views.excluir_material, name='excluir_material'),
]