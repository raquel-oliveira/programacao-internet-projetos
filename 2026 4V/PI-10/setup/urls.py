from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "tarefas/",
        include("tarefas.urls", namespace="tarefas"),
    ),
    path("usuarios/", include("usuarios.urls")),
    path(
        "logout/",
        LogoutView.as_view(next_page="/usuarios/login/"),
        name="logout",
    ),
    path("", RedirectView.as_view(url="/usuarios/login/")),
]