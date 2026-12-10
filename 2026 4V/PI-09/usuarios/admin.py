from django.contrib import admin
from .models import PerfilUsuario


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('user', 'matricula', 'tipo_usuario')
    search_fields = ('user__username', 'user__first_name', 'matricula')
    list_filter = ('tipo_usuario',)