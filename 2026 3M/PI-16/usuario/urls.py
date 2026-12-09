
from django.urls import path
from . import views

urlpatterns = [

    # Página inicial de escolha
    path('', views.acesso, name='acesso'),

    # Login
    path('login-aluno/', views.login_aluno, name='login_aluno'),
    path('login-admin/', views.login_admin, name='login_admin'),

    # Página principal
    path('home/', views.home, name='home'),

    # Logout
    path('logout/', views.logout_view, name='logout'),

    # Favoritos
    path('favoritos/', views.favoritos, name='favoritos'),

    # Perfil
    path('perfil/', views.perfil, name='perfil'),

    # Detalhes do livro
    path(
        'livro-detalhes/',
        views.livro_detalhes,
        name='livro_detalhes'
    ),

]
