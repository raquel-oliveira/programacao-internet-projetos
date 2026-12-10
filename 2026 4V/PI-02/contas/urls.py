from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_usuario, name="login"),
    path("login/", views.login_usuario, name="login"),
    path("logout/", views.sair_usuario, name="logout"),
    path("sair/", views.sair_usuario, name="sair"),
    path("cadastro/", views.cadastro_usuario, name="cadastro"),
    path("inicio/", views.inicio, name="inicio"),
    path("excluir-conta/", views.excluir_conta, name="excluir_conta"),
]