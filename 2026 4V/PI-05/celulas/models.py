from django.db import models
from copy import deepcopy
from pessoas.models import Lider
# Create your models here.
class Celula(models.Model):
    nome = models.CharField(max_length=20)
    numero = models.IntegerField()
    endereco = models.CharField(max_length=100, blank=True, null=True)
    lider = models.ForeignKey('pessoas.Lider', on_delete=models.SET_NULL, related_name='celulas_lideradas', null=True)

    # def __init__(self, nome, numero, lider):
    #     self.id=Celula._proximo_id
    #     Celula._proximo_id+=1
    #     self.nome=nome
    #     self.numero=numero
    #     self.lider=lider

    class Meta:
        
        constraints = [
            models.UniqueConstraint(
                fields=['nome', 'numero'], name='unique_nome_numero_combination'
            )
        ]
    
    def mudarLider(self, lider):
        lider=Lider.procurarPorNome(lider)
        self.lider = lider
        self.save()

    def deletarCelula(self):
        self.delete()
        return True

    def adicionarCelula(self):
        self.save()
        return True

    @classmethod
    def procurarPorNome(nome):
        celula = Celula.objects.filter(nome__icontains=nome)
        return celula

    @classmethod
    def procurarPorNomeNumero(nome, numero):
        celula = Celula.objects.filter(nome__icontains=nome)
        celula = celula.filter(numero__icontains=numero)
        return celula

    def multiplicarCelula(self):
        novaCelula = deepcopy(self)
        novaCelula['numero']+=1
        novaCelula.save()

class Congregacao(models.Model):
    nome = models.CharField(max_length=40)
    endereco = models.CharField(max_length=100, blank=True, null=True)
    pastor = models.ForeignKey('pessoas.Pastor', on_delete=models.SET_NULL, related_name='celulas_lideradas', null=True)
