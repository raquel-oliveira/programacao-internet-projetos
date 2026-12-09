from django.apps import AppConfig


class NotificacoesConfig(AppConfig):
    name = 'notificacoes'

    def ready(self):
        from . import signals  # noqa: F401