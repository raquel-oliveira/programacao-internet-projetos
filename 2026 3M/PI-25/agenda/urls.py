from django.urls import path
from . import views

urlpatterns = [
    path('inicio/', views.inicio, name="inicio"),

    path('compromissos/', views.lista, name="lista"),
    path('compromissos/<str:tipo>/novo/', views.criar, name="criar"),
    path('compromissos/<str:tipo>/<int:pk>/editar/', views.editar, name="editar"),
    path('compromissos/<str:tipo>/<int:pk>/excluir/', views.excluir, name="excluir"),
    path('tarefas/<int:pk>/concluir/', views.concluir, name="concluir"),
    path('calendarios/novo/', views.novo_calendario, name="novo_calendario"),
    path('calendarios/<int:pk>/excluir/',views.excluir_calendario,name='excluir_calendario'),
    path('calendarios/<int:pk>/editar/', views.editar_calendario, name='editar_calendario'),
]