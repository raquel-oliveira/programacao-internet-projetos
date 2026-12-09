
from django.contrib import admin
from .models import Categoria, Agendamento


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'criada_em')
    search_fields = ('nome',)


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = (
        'nome_responsavel',
        'matricula',
        'data',
        'hora_inicio',
        'hora_fim',
        'quantidade_pessoas'
    )

    search_fields = (
        'nome_responsavel',
        'matricula'
    )

    list_filter = (
        'data',
        'quantidade_pessoas'
    )

    ordering = ('data', 'hora_inicio')
