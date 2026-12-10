from django.urls import path, include
from . import views

urlpatterns = [
    path('login/', views.login_view, name="login"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('cadastroMembro/', views.cadastroPessoa, name="cadastroM"),
    path('listarMembro/', views.listarMembros, name="listarM"),
    path('cadastroLP/', views.cadastroLP, name="cadastroLP"),
    path('removerLP/', views.removerLP, name="removerLP"),
    path('listarLP/', views.listarLP, name="listarLP"),
    path('logout/', views.logout_view, name="logout"),
    path('deletar/', views.removerMembro, name="removerMembro")
]