from django import forms

from .models import Evento, Tarefa, Calendario

CAMPOS = ['titulo', 'descricao', 'data', 'horario', 'prioridade',
          'notificar', 'antecedencia_notificacao']

WIDGETS = {
    'data': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
    'horario': forms.TimeInput(attrs={'type': 'time'}, format='%H:%M'),
    'descricao': forms.Textarea(attrs={'rows': 3}),
}

LABELS = {
    'notificar': 'Quero ser notificado sobre esta atividade',
    'antecedencia_notificacao': 'Avisar com quanto tempo de antecedência?',
}


class NotificacaoFormMixin:
    def clean(self):
        dados = super().clean()
        if dados.get('notificar') and not dados.get('antecedencia_notificacao'):
            self.add_error('antecedencia_notificacao',
                           'Escolha com quanto tempo de antecedência quer ser avisado.')
        if not dados.get('notificar'):
            dados['antecedencia_notificacao'] = None
        return dados


class EventoForm(NotificacaoFormMixin, forms.ModelForm):
    class Meta:
        model = Evento
        fields = CAMPOS
        widgets = WIDGETS
        labels = LABELS


class TarefaForm(NotificacaoFormMixin, forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = CAMPOS
        widgets = WIDGETS
        labels = LABELS

class CalendarioForm(forms.ModelForm):
    class Meta:
        model = Calendario
        fields = ['nome']

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.usuario = usuario

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        repetidos = Calendario.objects.filter(usuario=self.usuario, nome__iexact=nome)
        if self.instance.pk:
            repetidos = repetidos.exclude(pk=self.instance.pk)
        if repetidos.exists():
            raise forms.ValidationError('Você já tem um calendário com esse nome.')
        return nome
    