from django import forms
from django.forms import BaseInlineFormSet, inlineformset_factory
from django.utils import timezone

from .models import (
    Alternativa,
    Avaliacao,
    Questao,
    Resposta,
)


class BootstrapModelForm(forms.ModelForm):
    """Adiciona classes Bootstrap aos campos do formulário."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            widget = field.widget

            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', 'form-check-input')
            elif isinstance(widget, forms.Select):
                widget.attrs.setdefault('class', 'form-select')
            else:
                widget.attrs.setdefault('class', 'form-control')


class AvaliacaoForm(BootstrapModelForm):
    class Meta:
        model = Avaliacao
        fields = ['titulo', 'descricao', 'inicio', 'fim']
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
            'inicio': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
            'fim': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def clean(self):
        dados = super().clean()
        inicio = dados.get('inicio')
        fim = dados.get('fim')

        if inicio and fim and inicio >= fim:
            self.add_error('fim', 'O encerramento deve ser depois do início.')

        return dados


class QuestaoForm(BootstrapModelForm):
    class Meta:
        model = Questao
        fields = ['enunciado', 'tipo', 'pontuacao']
        widgets = {
            'enunciado': forms.Textarea(attrs={'rows': 4}),
            'pontuacao': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
        }


class AlternativaForm(BootstrapModelForm):
    class Meta:
        model = Alternativa
        fields = ['texto', 'correta']


class AlternativaInlineFormSet(BaseInlineFormSet):
    """Valida o conjunto de alternativas de uma questão."""

    def clean(self):
        super().clean()

        if any(self.errors):
            return

        alternativas = []
        for form in self.forms:
            dados = getattr(form, 'cleaned_data', None)

            if not dados or dados.get('DELETE'):
                continue

            texto = dados.get('texto')
            if texto:
                alternativas.append(dados)

        tipo = getattr(self.instance, 'tipo', None)

        if tipo == Questao.Tipo.ABERTA:
            if alternativas:
                raise forms.ValidationError(
                    'Questões abertas não devem ter alternativas.'
                )

        elif tipo == Questao.Tipo.ALTERNATIVA:
            if len(alternativas) < 2:
                raise forms.ValidationError(
                    'Adicione pelo menos duas alternativas.'
                )

            corretas = sum(
                1 for alternativa in alternativas
                if alternativa.get('correta')
            )
            if corretas != 1:
                raise forms.ValidationError(
                    'Marque exatamente uma alternativa como correta.'
                )


AlternativaFormSet = inlineformset_factory(
    Questao,
    Alternativa,
    form=AlternativaForm,
    formset=AlternativaInlineFormSet,
    extra=4,
    can_delete=True,
)


class RespostaForm(BootstrapModelForm):
    class Meta:
        model = Resposta
        fields = ['texto', 'alternativa']
        widgets = {
            'texto': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Digite sua resposta',
            }),
        }

    def __init__(self, *args, questao=None, aluno=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.questao = questao or getattr(self.instance, 'questao', None)
        self.aluno = aluno

        if self.questao is None:
            raise ValueError(
                'Informe a questão ao criar ou editar uma resposta.'
            )

        if self.questao.tipo == Questao.Tipo.ABERTA:
            self.fields.pop('alternativa')
            self.fields['texto'].required = True

        else:
            self.fields.pop('texto')
            self.fields['alternativa'].required = True
            self.fields['alternativa'].queryset = (
                Alternativa.objects.filter(questao=self.questao)
            )
            self.fields['alternativa'].empty_label = 'Selecione uma alternativa'

    def clean(self):
        dados = super().clean()

        if not self.questao.avaliacao.esta_aberta:
            raise forms.ValidationError(
                'A avaliação não está dentro do período de respostas.'
            )

        alternativa = dados.get('alternativa')
        if (
            self.questao.tipo == Questao.Tipo.ALTERNATIVA
            and alternativa
            and alternativa.questao_id != self.questao.id
        ):
            self.add_error(
                'alternativa',
                'A alternativa selecionada não pertence a esta questão.',
            )

        return dados

    def save(self, commit=True):
        resposta = super().save(commit=False)
        resposta.questao = self.questao

        if self.aluno is not None:
            resposta.aluno = self.aluno

        if commit:
            resposta.save()

        return resposta