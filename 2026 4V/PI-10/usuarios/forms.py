from django import forms
from django.contrib.auth.models import User


class CadastroForms(forms.Form):
    nome = forms.CharField(label='Nome', max_length=64)
    email = forms.EmailField(label='E-mail', max_length=150)
    senha = forms.CharField(label='Senha', widget=forms.PasswordInput)
    confirmar_senha = forms.CharField(
        label='Confirmar senha',
        widget=forms.PasswordInput,
    )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(username=email).exists():
            raise forms.ValidationError(
                'Já existe uma conta com este e-mail.'
            )

        return email

    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get('senha')
        confirmar_senha = cleaned_data.get('confirmar_senha')

        if senha and confirmar_senha and senha != confirmar_senha:
            raise forms.ValidationError('As senhas não coincidem.')

        return cleaned_data


class LoginForms(forms.Form):
    username = forms.CharField(label='E-mail', max_length=150)
    password = forms.CharField(label='Senha', widget=forms.PasswordInput)