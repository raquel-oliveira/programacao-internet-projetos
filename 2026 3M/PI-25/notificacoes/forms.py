from django import forms

from .models import ConfiguracaoNotificacao

OPCOES_ANTECEDENCIA = [
    (5, '5 minutos'),
    (15, '15 minutos'),
    (30, '30 minutos'),
    (60, '1 hora'),
    (120, '2 horas'),
    (1440, '1 dia'),
]


class ConfiguracaoNotificacaoForm(forms.ModelForm):
    antecedencia = forms.TypedChoiceField(
        label='Avisar com antecedência de',
        choices=OPCOES_ANTECEDENCIA,
        coerce=int,
    )

    class Meta:
        model = ConfiguracaoNotificacao
        fields = ['antecedencia', 'ativa']
        labels = {'ativa': 'Receber notificações'}