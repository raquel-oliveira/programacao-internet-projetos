
import re

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone

from .models import Perfil, Consulta


def so_numeros(valor):
    """Remove tudo que não for número."""
    return re.sub(r'\D', '', valor)


# ==========================================
# FORMULÁRIO DE CADASTRO DE PACIENTES
# ==========================================

class CadastroForms(forms.Form):

    PLACEHOLDERS = {
        'nome': 'Digite seu nome completo',
        'email': 'Digite seu e-mail',
        'telefone': '(00) 00000-0000',
        'cpf': '000.000.000-00',
        'rua': 'Nome da rua',
        'numero': 'Nº',
        'cep': '00000-000',
        'bairro': 'Digite seu bairro',
        'cidade': 'Digite sua cidade',
        'senha': 'Crie uma senha',
        'confirmar_senha': 'Digite a senha novamente',
    }

    nome = forms.CharField(
        label='Nome completo',
        max_length=150
    )

    email = forms.EmailField(
        label='E-mail',
        max_length=150
    )

    telefone = forms.CharField(
        label='Telefone',
        max_length=15
    )

    cpf = forms.CharField(
        label='CPF',
        max_length=14
    )

    data_nascimento = forms.DateField(
        label='Data de nascimento',
        widget=forms.DateInput(
            attrs={'type': 'date'},
            format='%Y-%m-%d'
        )
    )

    rua = forms.CharField(
        label='Rua',
        max_length=150
    )

    numero = forms.CharField(
        label='Número',
        max_length=10
    )

    cep = forms.CharField(
        label='CEP',
        max_length=9
    )

    bairro = forms.CharField(
        label='Bairro',
        max_length=100
    )

    cidade = forms.CharField(
        label='Cidade',
        max_length=100
    )

    senha = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput
    )

    confirmar_senha = forms.CharField(
        label='Confirmar senha',
        widget=forms.PasswordInput
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for chave, campo in self.fields.items():

            campo.widget.attrs['class'] = 'form-control'

            if chave in self.PLACEHOLDERS:
                campo.widget.attrs['placeholder'] = (
                    self.PLACEHOLDERS[chave]
                )

    # Verifica e-mail duplicado
    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(username__iexact=email).exists():
            raise forms.ValidationError(
                'Este e-mail já está cadastrado.'
            )

        return email

    # Verifica CPF
    def clean_cpf(self):
        cpf = so_numeros(self.cleaned_data['cpf'])

        if len(cpf) != 11:
            raise forms.ValidationError(
                'O CPF deve ter 11 números.'
            )

        if Perfil.objects.filter(cpf=cpf).exists():
            raise forms.ValidationError(
                'Este CPF já está cadastrado.'
            )

        return cpf

    # Verifica telefone
    def clean_telefone(self):
        telefone = so_numeros(
            self.cleaned_data['telefone']
        )

        if len(telefone) not in (10, 11):
            raise forms.ValidationError(
                'Informe o telefone com DDD.'
            )

        return telefone

    # Verifica CEP
    def clean_cep(self):
        cep = so_numeros(self.cleaned_data['cep'])

        if len(cep) != 8:
            raise forms.ValidationError(
                'O CEP deve ter 8 números.'
            )

        return cep

    # Verifica as senhas
    def clean(self):
        cleaned_data = super().clean()

        senha = cleaned_data.get('senha')
        confirmar_senha = cleaned_data.get('confirmar_senha')

        if senha and confirmar_senha:

            if senha != confirmar_senha:
                self.add_error(
                    'confirmar_senha',
                    'As senhas não coincidem.'
                )

        if senha:
            try:
                validate_password(senha)

            except forms.ValidationError as erro:
                self.add_error('senha', erro)

        return cleaned_data


# ==========================================
# FORMULÁRIO DE AGENDAMENTO
# ==========================================

class AgendamentoForm(forms.ModelForm):

    data_hora = forms.DateTimeField(
        label='Data e horário da consulta',

        input_formats=[
            '%Y-%m-%dT%H:%M'
        ],

        widget=forms.DateTimeInput(
            attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            },
            format='%Y-%m-%dT%H:%M'
        )
    )

    motivo = forms.CharField(
        label='Motivo da consulta',

        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descreva o motivo da consulta'
            }
        )
    )

    class Meta:
        model = Consulta
        fields = ['data_hora', 'motivo']

    def clean_data_hora(self):
        data = self.cleaned_data['data_hora']

        if data <= timezone.now():
            raise forms.ValidationError(
                'Escolha uma data e horário futuros.'
            )

        return data


# ==========================================
# FORMULÁRIO DE JUSTIFICATIVA DE CANCELAMENTO
# ==========================================

class CancelamentoConsultaForm(forms.Form):

    justificativa_cancelamento = forms.CharField(
        label='Justificativa do cancelamento',

        min_length=10,
        max_length=1000,

        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': (
                    'Informe o motivo pelo qual '
                    'a consulta não poderá ser realizada.'
                )
            }
        ),

        error_messages={
            'required': 'A justificativa é obrigatória.',
            'min_length': 'Explique melhor o motivo do cancelamento.',
            'max_length': 'A justificativa deve ter no máximo 1000 caracteres.'
        }
    )
