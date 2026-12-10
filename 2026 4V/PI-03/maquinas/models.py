from django.db import models
from django.utils import timezone
from usuarios.models import Usuario

# Create your models here.
class Solicitacao(models.Model):
    modelo_computador = models.CharField(max_length=30)
    problema = models.CharField(max_length=100)
    descricao = models.TextField(max_length=500, null=True, blank=True)
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, null=True, blank=True)

    removida = models.BooleanField(default=False)
    removida_em = models.DateTimeField(null=True, blank=True)
    
    def remover(self):
        self.removida = True
        self.removida_em = timezone.now()
        self.save()

    def __str__(self):
        return self.modelo_computador

class Maquina(models.Model):
    modelo_computador = models.CharField(max_length=30)
    modelo_processador = models.CharField(max_length=20, null=True, blank=True)
    defeito = models.CharField(null=True, blank=True)
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)

    removida = models.BooleanField(default=False)
    removida_em = models.DateTimeField(null=True, blank=True)
    
    def remover(self):
        self.removida = True
        self.removida_em = timezone.now()
        self.save()

    def __str__(self):
        return f'{self.modelo_computador} - {self.usuario.nome}'
    
class Manutencao(models.Model):
    procedimento = models.CharField(max_length=300)
    data = models.DateTimeField()
    tecnico = models.ForeignKey(Usuario, on_delete=models.CASCADE,limit_choices_to={'tipo':Usuario.TipoUsuario.Tecnico})
    maquina = models.ForeignKey(Maquina, on_delete=models.CASCADE, related_name='manutencoes')

    removida = models.BooleanField(default=False)
    removida_em = models.DateTimeField(null=True, blank=True)
    
    def remover(self):
        self.removida = True
        self.removida_em = timezone.now()
        self.save()
        
    def __str__(self):
        return f"({self.maquina or 'Sem maquina'}) ({self.tecnico or 'Sem técnico'}) {self.data} "