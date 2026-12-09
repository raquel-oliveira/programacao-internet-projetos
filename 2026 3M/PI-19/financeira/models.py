from django.conf import settings
from django.db import models
from django.utils import timezone
import uuid

class CategoriaFinanceira(models.Model):
    TIPOS=[('R','Receita'),('D','Despesa'),('A','Ambos')]
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='categorias_financeiras',null=True,blank=True)
    nome=models.CharField(max_length=50)
    tipo=models.CharField(max_length=1,choices=TIPOS,default='A')
    icone=models.CharField(max_length=12,default='💰')
    class Meta: ordering=['nome']; unique_together=[('usuario','nome')]
    def __str__(self): return self.nome

class Transacao(models.Model):
    TIPOS=[('R','Receita'),('D','Despesa')]
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='transacoes')
    tipo=models.CharField(max_length=1,choices=TIPOS)
    valor=models.DecimalField(max_digits=12,decimal_places=2)
    descricao=models.CharField(max_length=140)
    categoria=models.ForeignKey(CategoriaFinanceira,on_delete=models.PROTECT,related_name='transacoes')
    data=models.DateField(default=timezone.localdate)
    criada_em=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-data','-criada_em']
    def __str__(self): return f'{self.get_tipo_display()}: {self.descricao} ({self.valor})'

class LimiteCategoria(models.Model):
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='limites')
    categoria=models.ForeignKey(CategoriaFinanceira,on_delete=models.CASCADE)
    valor=models.DecimalField(max_digits=12,decimal_places=2)
    mes=models.PositiveSmallIntegerField(default=0) # 0 = limite mensal recorrente
    ano=models.PositiveSmallIntegerField(default=0)
    class Meta: unique_together=[('usuario','categoria','mes','ano')]

class MetaFinanceira(models.Model):
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='metas_financeiras')
    nome=models.CharField(max_length=100)
    valor_alvo=models.DecimalField(max_digits=12,decimal_places=2)
    valor_atual=models.DecimalField(max_digits=12,decimal_places=2,default=0)
    prazo=models.DateField()
    criada_em=models.DateTimeField(auto_now_add=True)
    concluida=models.BooleanField(default=False)
    @property
    def progresso(self): return min(100, int((self.valor_atual/self.valor_alvo*100) if self.valor_alvo else 0))

class VinculoResponsavel(models.Model):
    jovem=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='vinculos_com_responsavel')
    responsavel=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='vinculos_com_jovem',null=True,blank=True)
    email_responsavel=models.EmailField()
    token=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    confirmado=models.BooleanField(default=False)
    criado_em=models.DateTimeField(auto_now_add=True)
    class Meta: unique_together=[('jovem','email_responsavel')]

class Alerta(models.Model):
    """Alerta de limite gravado para consulta posterior (UC12)."""
    NIVEIS=[('A','Aviso preventivo (80%)'),('L','Limite atingido (100%)')]
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='alertas')
    categoria=models.ForeignKey(CategoriaFinanceira,on_delete=models.CASCADE)
    nivel=models.CharField(max_length=1,choices=NIVEIS)
    mes=models.PositiveSmallIntegerField()
    ano=models.PositiveSmallIntegerField()
    percentual=models.PositiveIntegerField()
    valor_gasto=models.DecimalField(max_digits=12,decimal_places=2)
    valor_limite=models.DecimalField(max_digits=12,decimal_places=2)
    criado_em=models.DateTimeField(auto_now_add=True)
    lida=models.BooleanField(default=False)
    class Meta: ordering=['-criado_em']; unique_together=[('usuario','categoria','mes','ano','nivel')]
