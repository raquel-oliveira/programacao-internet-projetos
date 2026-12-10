from django import forms
from .models import Maquina
from usuarios.models import Usuario

class CadastroSolicitacaoForm(forms.Form):
    modelo_computador = forms.CharField(
        label='Modelo ou Marca *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o modelo/marca da máquina',
            'autocomplete':'name',
        })
    )
    problema = forms.CharField(
        label='Problema *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o problema da máquina',
            'autocomplete':'name',
        })
    )
    descricao = forms.CharField(
            label='Descricao',
            required=False,
            widget=forms.Textarea(attrs={
                'class':'form-control',
                'placeholder':'Informe o problema da máquina',
                'autocomplete':'name',
                'rows': 3
            })
        )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class CadastroMaquinaForm(forms.Form):
    modelo_computador = forms.CharField(
        label='Modelo/marca da máquina *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o modelo/marca da máquina',
            'autocomplete':'name',
        })
    )
    modelo_processador = forms.CharField(
        label='Modelo do processador',
        required=False,
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o modelo do processador',
            'autocomplete':'name',
        })
    )
    defeito = forms.CharField(
        label='Defeito *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o defeito da máquina',
            'autocomplete':'name',
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class RegistrarManutencao(forms.Form):
    maquina = forms.ModelChoiceField(
        label='Máquina *',
        queryset = Maquina.objects.all(),
        empty_label = 'Selecione a máquina em que a manutenção foi feita.',
        widget = forms.Select(attrs={
            'class':'form-control',
            'autofocus': True,
        })
    )
    procedimento = forms.CharField(
        label='Procedimento realizado *',
        widget = forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o procedimento realizado',
            'autocomplete':'name',
        })
    )
    data = forms.DateTimeField(
        label='Data de entrada *',
        input_formats=['%Y-%m-%dT%H:%M:%S', '%Y-%m-%d %H:%M:%S'],
        widget = forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M:%S',
            attrs={
                'class':'form-control',
                'type': 'datetime-local',
                'step': 1, # sem isso, o seletor mostra só horas e minutos. Com step=1, os segundos aparecem.
            }
        )
    )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data
    
class EdicaoSolicitacaoForm(forms.Form):
    proprietario = forms.ModelChoiceField(
        label='Proprietário a máquina *',
        queryset = Usuario.objects.all(),
        empty_label = 'Selecione o proprietário da solicitação.',
        widget = forms.Select(attrs={
            'class':'form-control',
            'autofocus':True
    }))
    modelo_maquina = forms.CharField(
        label='Modelo/marca da máquina *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o modelo/marca da máquina',
            'autocomplete':'name',
        })
    )
    problema = forms.CharField(
        label='Problema *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o defeito da máquina',
            'autocomplete':'name',
        })
    )
    descricao = forms.CharField(
        label = 'Descrição',
        required= False,
        widget = forms.Textarea(attrs={
            'class':'form-control',
            'placeholder':'Descreva o porblema da máquina.',
            'autocomplete':'name',
            'rows': 3
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class EdicaoMaquinaForm(forms.Form):
    proprietario = forms.ModelChoiceField(
        label='Proprietário a máquina *',
        queryset = Usuario.objects.all(),
        empty_label = 'Selecione o proprietário da máquina.',
        widget = forms.Select(attrs={
            'class':'form-control',
            'autofocus':True
        }))
    modelo_computador = forms.CharField(
        label='Modelo/marca da máquina *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o modelo/marca da máquina',
            'autocomplete':'name',
        })
    )
    modelo_processador = forms.CharField(
        label='Modelo do processador da máquina',
        required= False,
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o modelo/marca da máquina',
            'autocomplete':'name',
        })
    )
    defeito = forms.CharField(
        label='Defeito *',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o defeito da máquina',
            'autocomplete':'name',
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class EdicaoManutencaoForm(forms.Form):
    maquina = forms.ModelChoiceField(
        label='Máquina *',
        queryset = Maquina.objects.all(),
        empty_label = 'Selecione a máquina em que a manutenção foi feita.',
        widget = forms.Select(attrs={
            'class':'form-control',
            'autofocus': True,
        })
    )
    tecnico = forms.ModelChoiceField(
            label='Técnico que fez a manutenção *',
            queryset = Usuario.objects.all(),
            empty_label = 'Selecione o técnico que realizou a manutenção.',
            widget = forms.Select(attrs={
                'class':'form-control',
                'autofocus':True
        })
    )
    procedimento = forms.CharField(
        label='Procedimento realizado *',
        widget = forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Informe o procedimento realizado',
            'autocomplete':'name',
        })
    )
    data = forms.DateTimeField(
        label='Data de entrada *',
        input_formats=['%Y-%m-%dT%H:%M:%S', '%Y-%m-%d %H:%M:%S'],
        widget = forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M:%S',
            attrs={
                'class':'form-control',
                'type': 'datetime-local',
                'step': 1, # sem isso, o seletor mostra só horas e minutos. Com step=1, os segundos aparecem.
            }
        )
    )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data