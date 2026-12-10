from django.contrib import admin
from .models import Material, Movimentacao, Emprestimo


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('nome', 'codigo', 'categoria', 'quantidade', 'estoque_minimo', 'tipo')
    search_fields = ('nome', 'codigo', 'categoria')
    list_filter = ('tipo', 'categoria')


@admin.register(Movimentacao)
class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('data', 'material', 'tipo', 'quantidade', 'usuario', 'setor')
    list_filter = ('tipo', 'data')
    search_fields = ('material__nome', 'requisitante', 'setor')


@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = ('material', 'usuario_nome', 'matricula', 'data_emprestimo', 'data_prevista', 'devolvido')
    list_filter = ('devolvido',)
    search_fields = ('material__nome', 'usuario_nome', 'matricula')