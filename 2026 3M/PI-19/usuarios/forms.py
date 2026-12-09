from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone


class CadastroForms(forms.Form):  # formulario da tela de criacao de conta
    nome = forms.CharField(
        label='Nome',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite seu nome completo',
            'autocomplete': 'name',
            'autofocus': True,
        }),
    )
    email = forms.EmailField(  # EmailField valida o formato
        label='E-mail',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite seu e-mail',
            'autocomplete': 'email',
        }),
    )
    nascimento = forms.DateField(label='Data de nascimento', widget=forms.DateInput(attrs={'class':'form-control','type':'date'}))
    email_responsavel = forms.EmailField(label='E-mail do responsável (se menor de idade)', required=False, widget=forms.EmailInput(attrs={'class':'form-control','placeholder':'responsavel@email.com'}))
    senha = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Crie uma senha',
            'autocomplete': 'new-password',
        }),
    )
    confirmar_senha = forms.CharField(
        label='Confirme a senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite a senha novamente',
            'autocomplete': 'new-password',
        }),
    )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(username__iexact=email).exists():
            raise forms.ValidationError('Já existe uma conta com este e-mail.')
        return email

    def clean_email_responsavel(self):
        return self.cleaned_data['email_responsavel'].strip().lower()

    def clean_senha(self):
        senha = self.cleaned_data['senha']
        validate_password(senha)  # regras definidas em AUTH_PASSWORD_VALIDATORS
        return senha

    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get('senha')
        confirmar_senha = cleaned_data.get('confirmar_senha')

        if senha and confirmar_senha and senha != confirmar_senha:
            self.add_error('confirmar_senha', 'As senhas não coincidem.')
        nascimento = cleaned_data.get('nascimento')
        email_resp = cleaned_data.get('email_responsavel', '').strip()
        if nascimento:
            hoje = timezone.localdate()
            idade = hoje.year - nascimento.year - ((hoje.month, hoje.day) < (nascimento.month, nascimento.day))
            if idade < 18 and not email_resp:
                self.add_error('email_responsavel', 'Para menores de 18 anos, informe o e-mail do responsável legal.')

        return cleaned_data
