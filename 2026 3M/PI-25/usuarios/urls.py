from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('usuarios/', views.usuarios, name="usuarios"),
    path('sair/', views.logout, name="logout"),
    path('', views.login, name="login"),
    path('cadastro/', views.cadastro, name="cadastro"),

    # Recuperação de senha
    path('senha/esqueci/',
         auth_views.PasswordResetView.as_view(
             template_name='usuarios/recuperar_senha.html',
             email_template_name='usuarios/email_recuperar_senha.txt',
             subject_template_name='usuarios/email_assunto.txt',
         ),
         name='password_reset'),
    path('senha/esqueci/enviado/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='usuarios/recuperar_senha_enviado.html'),
         name='password_reset_done'),
    path('senha/redefinir/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='usuarios/redefinir_senha.html'),
         name='password_reset_confirm'),
    path('senha/redefinir/concluido/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='usuarios/redefinir_senha_concluido.html'),
         name='password_reset_complete'),

    path('tema/salvar/',views.salvar_tema,name='salvar_tema'),
    path('perfil/foto/', views.salvar_foto, name='salvar_foto'),
]