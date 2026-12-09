from django.contrib import admin
from .models import Categoria, Tarefa


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome", "criada_em")
    search_fields = ("nome",)


@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "usuario", "categoria", "prazo", "prioridade", "status")
    list_filter = ("status", "prioridade", "categoria")
    search_fields = ("titulo", "descricao")
