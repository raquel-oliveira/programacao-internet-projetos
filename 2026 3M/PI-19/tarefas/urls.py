from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tarefas, name='lista_tarefas'),
    path('nova/', views.form_tarefa, name='form_tarefa'),
    path('<int:pk>/editar/', views.editar_tarefa, name='editar_tarefa'),
    path('<int:pk>/excluir/', views.excluir_tarefa, name='excluir_tarefa'),
    path('<int:pk>/status/', views.alterar_status, name='alterar_status'),
    path('categorias/', views.categorias, name='categorias'),
    path('categorias/<int:pk>/excluir/', views.excluir_categoria, name='excluir_categoria'),
]
