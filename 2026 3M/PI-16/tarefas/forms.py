
from django import forms
from .models import Agendamento
from datetime import date, timedelta, time


class AgendamentoForm(forms.ModelForm):

    class Meta:
        model = Agendamento

        fields = [
            'nome_responsavel',
            'matricula',
            'data',
            'hora_inicio',
            'hora_fim',
            'quantidade_pessoas'
        ]

        widgets = {
            'nome_responsavel': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Digite o nome do responsável'
            }),
            'matricula': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Digite a matrícula'
            }),
            'data': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'hora_inicio': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'hora_fim': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'quantidade_pessoas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '3',
                'max': '7',
                'placeholder': 'De 3 a 7 pessoas'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Todos os campos são obrigatórios
        for campo in self.fields.values():
            campo.required = True
            campo.widget.attrs['required'] = 'required'

    def clean(self):
        cleaned_data = super().clean()

        data = cleaned_data.get('data')
        hora_inicio = cleaned_data.get('hora_inicio')
        hora_fim = cleaned_data.get('hora_fim')
        quantidade = cleaned_data.get('quantidade_pessoas')

        # Validação da quantidade de pessoas
        if quantidade is not None and not (3 <= quantidade <= 7):
            self.add_error(
                'quantidade_pessoas',
                'A quantidade deve ser entre 3 e 7 pessoas.'
            )

        # Só continua as validações de data e horário
        # quando os três campos estiverem preenchidos.
        if data and hora_inicio and hora_fim:

            hoje = date.today()

            if data < hoje:
                self.add_error(
                    'data',
                    'Não é possível agendar para datas passadas.'
                )

            if data > hoje + timedelta(days=7):
                self.add_error(
                    'data',
                    'Só é possível agendar com até 7 dias de antecedência.'
                )

            if data.weekday() > 4:
                self.add_error(
                    'data',
                    'A biblioteca só aceita agendamentos de segunda a sexta-feira.'
                )

            if hora_inicio >= hora_fim:
                self.add_error(
                    'hora_fim',
                    'O horário de término deve ser depois do início.'
                )
            else:
                manha_abre = time(8, 0)
                manha_fecha = time(12, 0)
                tarde_abre = time(13, 0)
                tarde_fecha = time(18, 30)

                na_manha = (
                    hora_inicio >= manha_abre
                    and hora_fim <= manha_fecha
                )

                na_tarde = (
                    hora_inicio >= tarde_abre
                    and hora_fim <= tarde_fecha
                )

                if not (na_manha or na_tarde):
                    self.add_error(
                        'hora_inicio',
                        'O horário deve estar entre 08:00 e 12:00, '
                        'ou entre 13:00 e 18:30.'
                    )

                minutos_inicio = (
                    hora_inicio.hour * 60 + hora_inicio.minute
                )
                minutos_fim = (
                    hora_fim.hour * 60 + hora_fim.minute
                )

                if (minutos_fim - minutos_inicio) > 120:
                    self.add_error(
                        'hora_fim',
                        'O agendamento pode durar no máximo 2 horas.'
                    )

                # Verifica se existe outro agendamento no mesmo horário
                conflitos = Agendamento.objects.filter(
                    data=data,
                    hora_inicio__lt=hora_fim,
                    hora_fim__gt=hora_inicio
                )

                if self.instance.pk:
                    conflitos = conflitos.exclude(pk=self.instance.pk)

                if conflitos.exists():
                    self.add_error(
                        None,
                        'Este horário já está reservado por outro grupo. '
                        'Escolha outro horário.'
                    )

        return cleaned_data
