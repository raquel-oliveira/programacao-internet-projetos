from django.contrib import admin
from .models import Emprestimo


@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = (
        'tipo_material',
        'matricula_estudante',
        'matricula_bolsista',
        'data_saida',
        'data_devolucao',
        'estado_devolucao',
    )

    search_fields = (
        'tipo_material',
        'matricula_estudante',
        'matricula_bolsista',
    )

    list_filter = (
        'data_saida',
        'data_devolucao',
        'estado_devolucao',
    )
    admin.site.site_header = "NUARTE — Administração"
admin.site.site_title = "NUARTE"
admin.site.index_title = "Gerenciamento de materiais"