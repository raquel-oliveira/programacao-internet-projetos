
from django import forms
from .models import Tarefa, Cliente, Categoria


class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = [
            'titulo',
            'descricao',
            'categoria',
            'cliente',
            'prioridade',
            'status',
            'prazo'
        ]

        widgets = {
            'prazo': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            )
        }

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['categoria'].queryset = Categoria.objects.filter(
            usuario=usuario
        ) if usuario is not None else Categoria.objects.none()

        self.fields['cliente'].queryset = Cliente.objects.filter(
            usuario=usuario
        ) if usuario is not None else Cliente.objects.none()


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = [
            'nome',
            'email',
            'telefone',
            'cpf_cnpj',
            'endereco',
            'observacoes'
        ]



class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'descricao']

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.usuario = usuario

    def clean_nome(self):
        nome = self.cleaned_data['nome']

        existe = Categoria.objects.filter(
            nome=nome,
            usuario=self.usuario
        ).exclude(pk=self.instance.pk).exists()

        if existe:
            raise forms.ValidationError(
                'Você já possui uma categoria com esse nome.'
            )

        return nome

