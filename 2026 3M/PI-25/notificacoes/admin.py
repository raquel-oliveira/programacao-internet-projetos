from django.contrib import admin

from .models import ConfiguracaoNotificacao, Notificacao


class ConfiguracaoNotificacaoAdmin(admin.ModelAdmin):
    list_display = ('configuracao_usuario', 'antecedencia', 'ativa')
    list_filter = ('ativa',)


class NotificacaoAdmin(admin.ModelAdmin):
    list_display = ('mensagem', 'compromisso', 'data_envio', 'status', 'lida')
    list_filter = ('status', 'lida')
    search_fields = ('mensagem',)


admin.site.register(ConfiguracaoNotificacao, ConfiguracaoNotificacaoAdmin)
admin.site.register(Notificacao, NotificacaoAdmin)

