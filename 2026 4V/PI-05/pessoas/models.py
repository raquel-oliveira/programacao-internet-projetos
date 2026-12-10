from django.db import models
from django.contrib.auth.models import User
from django import forms
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractBaseUser

# Create your models here.
from datetime import date, datetime

class Usuario(models.Model):
    nomeUsuario = models.CharField(max_length=30, primary_key=True)
    senha = models.CharField(max_length=20)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        abstract=True

    def mudarSenha(self, novaSenha):
        self.senha = novaSenha

    def adicionarUsuario(self):
        usuario = User.objects.create_user(username=self.nomeUsuario, password=self.senha)
        self.usuario = usuario
        self.save()
        return True
    
    def deletar(self):
        self.delete()
        return True

    def procurarPorNome(nome):
        usuario = Usuario.objects.filter(nome__icontains=nome)
        return usuario


class Membro(models.Model):
    nome = models.CharField(max_length=40)
    dataNascimento = models.DateField()
    batizado = models.BooleanField()
    conversao = models.DateField(null=True, blank=True)
    congregacao = models.CharField(max_length=30)
    celula = models.ForeignKey('celulas.Celula', on_delete=models.SET_NULL, null=True, blank=True, related_name='pessoas')
    dataCelula = models.DateField(null=True, blank=True)
    telefone = models.CharField(null=True, blank=True, max_length=20)
    frequencia = models.IntegerField(default=0)
    endereco = models.CharField(max_length=100, null=True, blank=True)
    _proximo_id = 1

    def __init__(self, nome, dataNascimento, batizado, conversao, congregacao, celula, dataCelula, endereco, telefone):
        self.id = self._proximo_id
        self.nome=nome
        self.dataNascimento=dataNascimento
        self.batizado=batizado
        self.conversao=conversao
        self.congregacao=congregacao
        self.celula=celula
        self.dataCelula=dataCelula
        self.endereco=endereco
        self.telefone=telefone
        self.frequencia=0
        self._proximo_id+=1

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def adicionarMembro(self):
        self.save()
        return True

    def deletar(self):
        self.delete()
        return True

    def addFreq(self):
        self.frequencia+=1
        self.save()

    @classmethod
    def procurarPorNome(nome):
        membro = Membro.objects.filter(nome__icontains=nome)
        return membro

    @classmethod
    def procurarPorNomeDataNascimento(nome, dataNascimento):
        membro = Membro.objects.filter(nome__icontains=nome, dataNascimento__icontains=dataNascimento)
        return membro

    def mudarCelula(self, celula):
        self.celula = celula
        self.save()

    def mudarCongregacao(self, congregacao):
        self.congregacao=congregacao
        self.save()

    @classmethod
    def calcularPorcentFreq(self):
        def getUltimaSegunda(data):
            dataOutra = datetime.fromtimestamp(data.timestamp()-((data.weekday()+5)*86400))
            return dataOutra
        
        hoje = datetime.today().replace(hour=0, minute=0, second=0, microsecond=0)
        # Pegar o tempo decorrido entre a ultima segunda da dataCelula e a ultima segunda a partir de hoje
        tempo = getUltimaSegunda(hoje).timestamp()-getUltimaSegunda(self.dataCelula).timestamp()
        frequencias = tempo/604800 # Divide por uma semana para conseguir o número de segundas

        return self.frequencia/frequencias # Retorna a % da frequência


class Lider(Membro, Usuario):
    pass


class Pastor(Membro, Usuario):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

class Administrador(Usuario):
    def adicionar(self):
        admin = User.objects.create_superuser(username=self.nomeUsuario, password=str(self.senha))
        self.admin = admin
        admin.save()
        return True

# class MembroForm(forms.ModelForm):
#     from celulas.models import Celula
#     celula = forms.ModelChoiceField(
#         queryset=Celula.objects.all()
#         empty_label="Selecione uma célula"
#     )

#     class Meta:
#         model= Membro
#         fields=['nome', 'celula', 'telefone', 'dataNascimento', 'batizado', 'conversao', 'congregacao', 'dataCelula', 'endereco', 'frequencia']

