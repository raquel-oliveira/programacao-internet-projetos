from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('configuracoes/', views.configuracoes, name='configuracoes'),
    path('logout/', views.logout, name='logout'),
    path('senha/redefinir/', auth_views.PasswordResetView.as_view(template_name='usuarios/password_reset.html', email_template_name='usuarios/password_reset_email.txt', success_url='/usuarios/senha/enviado/'), name='password_reset'),
    path('senha/enviado/', auth_views.PasswordResetDoneView.as_view(template_name='usuarios/password_reset_done.html'), name='password_reset_done'),
    path('senha/confirmar/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='usuarios/password_reset_confirm.html', success_url='/usuarios/senha/concluida/'), name='password_reset_confirm'),
    path('senha/concluida/', auth_views.PasswordResetCompleteView.as_view(template_name='usuarios/password_reset_complete.html'), name='password_reset_complete'),
]
