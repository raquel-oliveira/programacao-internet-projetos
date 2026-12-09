from django import forms
from .models import Emprestimo


class EmprestimoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = [
            'data_saida',
            'tipo_material',
            'matricula_estudante',
            'matricula_bolsista',
        ]


class DevolucaoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = [
            'data_devolucao',
            'estado_devolucao',
        ]