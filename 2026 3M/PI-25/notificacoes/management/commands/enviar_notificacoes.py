import time

from django.core.management.base import BaseCommand
from django.utils import timezone

from notificacoes.models import Notificacao


class Command(BaseCommand):
    help = 'Envia as notificações pendentes cujo horário de envio já chegou.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--continuo',
            action='store_true',
            help='Repete a verificação a cada 60 segundos (Ctrl+C para parar).',
        )

    def handle(self, *args, **options):
        if not options['continuo']:
            self._enviar_vencidas()
            return

        self.stdout.write('Verificando a cada 60 segundos. Ctrl+C para parar.')
        try:
            while True:
                self._enviar_vencidas()
                time.sleep(60)
        except KeyboardInterrupt:
            self.stdout.write('Encerrado.')

    def _enviar_vencidas(self):
        vencidas = Notificacao.objects.filter(
            status=Notificacao.Status.PENDENTE,
            data_envio__lte=timezone.now(),
        ).select_related('compromisso__usuario')

        enviadas = 0
        for notificacao in vencidas:
            try:
                if notificacao.enviar():
                    enviadas += 1
            except Exception as erro:
                # uma falha não pode impedir as demais; esta continua PENDENTE
                self.stderr.write(f'Falha na notificação {notificacao.pk}: {erro}')

        self.stdout.write(self.style.SUCCESS(f'{enviadas} notificação(ões) enviada(s).'))