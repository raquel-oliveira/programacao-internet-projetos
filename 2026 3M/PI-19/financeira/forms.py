from django import forms
from .models import Transacao, CategoriaFinanceira, MetaFinanceira, LimiteCategoria
from django.utils import timezone
from decimal import Decimal
class TransacaoForm(forms.ModelForm):
    class Meta:
        model=Transacao; fields=['tipo','descricao','valor','categoria','data']
        widgets={'tipo':forms.Select(attrs={'class':'form-control'}),'descricao':forms.TextInput(attrs={'class':'form-control','placeholder':'Ex.: mesada, lanche...'}),'valor':forms.NumberInput(attrs={'class':'form-control','step':'0.01','min':'0.01'}),'categoria':forms.Select(attrs={'class':'form-control'}),'data':forms.DateInput(attrs={'class':'form-control','type':'date'})}
    def __init__(self,*args,usuario=None,**kwargs):
        super().__init__(*args,**kwargs)
        if usuario: self.fields['categoria'].queryset=CategoriaFinanceira.objects.filter(models_q(usuario))
    def clean_valor(self):
        valor=self.cleaned_data['valor']
        if valor <= Decimal('0'):
            raise forms.ValidationError('O valor deve ser maior que zero.')
        return valor
    def clean(self):
        data=super().clean(); categoria=data.get('categoria'); tipo=data.get('tipo')
        if categoria and tipo and categoria.tipo not in (tipo,'A'):
            self.add_error('categoria','Essa categoria não corresponde ao tipo selecionado.')
        return data
def models_q(usuario):
    from django.db.models import Q
    return Q(usuario=usuario)|Q(usuario__isnull=True)


class CategoriaFinanceiraForm(forms.ModelForm):
    class Meta:
        model = CategoriaFinanceira
        fields = ['nome', 'tipo', 'icone']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 50}),
            'tipo': forms.Select(attrs={'class': 'form-control'}),
            'icone': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 12, 'placeholder': 'Ex.: 🎨'}),
        }

    def __init__(self, *args, usuario, **kwargs):
        self.usuario = usuario
        super().__init__(*args, **kwargs)
        self.fields['icone'].required = False

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        duplicada = CategoriaFinanceira.objects.filter(usuario=self.usuario, nome__iexact=nome)
        if self.instance.pk:
            duplicada = duplicada.exclude(pk=self.instance.pk)
        if duplicada.exists():
            raise forms.ValidationError('Você já tem uma categoria com esse nome.')
        return nome

    def clean_tipo(self):
        tipo = self.cleaned_data['tipo']
        if self.instance.pk and tipo != 'A':
            tipos_usados = Transacao.objects.filter(categoria=self.instance).values_list('tipo', flat=True).distinct()
            if any(tipo_usado != tipo for tipo_usado in tipos_usados):
                raise forms.ValidationError('Essa categoria já tem movimentações do outro tipo. Escolha “Ambos” ou mantenha o tipo atual.')
        return tipo

    def save(self, commit=True):
        categoria = super().save(commit=False)
        categoria.usuario = self.usuario
        if not categoria.icone:
            categoria.icone = '💰'
        if commit:
            categoria.save()
        return categoria
class MetaForm(forms.ModelForm):
    def clean_prazo(self):
        prazo=self.cleaned_data['prazo']
        if self.instance.pk and prazo==self.instance.prazo: return prazo  # prazo nao alterado na edicao
        if prazo <= timezone.localdate():
            raise forms.ValidationError('A data limite deve ser futura.')
        return prazo
    class Meta:
        model=MetaFinanceira; fields=['nome','valor_alvo','prazo']
        widgets={'nome':forms.TextInput(attrs={'class':'form-control'}),'valor_alvo':forms.NumberInput(attrs={'class':'form-control','min':'0.01','step':'0.01'}),'prazo':forms.DateInput(attrs={'class':'form-control','type':'date'})}
class LimiteForm(forms.ModelForm):
    class Meta:
        model=LimiteCategoria; fields=['categoria','valor']
        widgets={'categoria':forms.Select(attrs={'class':'form-control'}),'valor':forms.NumberInput(attrs={'class':'form-control','min':'0.01','step':'0.01'})}
    def __init__(self,*args,usuario=None,**kwargs):
        super().__init__(*args,**kwargs)
        if usuario: self.fields['categoria'].queryset=CategoriaFinanceira.objects.filter(tipo__in=['D','A']).filter(models_q(usuario))
