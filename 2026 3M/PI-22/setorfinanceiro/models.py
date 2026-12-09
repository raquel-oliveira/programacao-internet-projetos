
# Importa o módulo de modelos do Django, responsável pela criação das tabelas do banco de dados.
from django.db import models

# Importa Decimal para trabalhar com valores monetários com precisão.
from decimal import Decimal

# Permite acessar as configurações do projeto, incluindo o modelo de usuário.
from django.conf import settings

# Importa o validador que impede o cadastro de valores menores que o mínimo definido.
from django.core.validators import MinValueValidator


# ==========================================================
# CLASSE CATEGORIA
# Responsável por cadastrar e organizar as categorias
# de receitas e despesas de cada usuário.
# ==========================================================

class Categoria(models.Model):

    # Define os tipos de categorias permitidos no sistema.
    # O primeiro valor é armazenado no banco de dados.
    # O segundo valor é apresentado ao usuário.
    TIPOS = [
        ("receita", "Receita"),
        ("despesa", "Despesa"),
    ]

    # Relaciona cada categoria a um usuário.
    # ForeignKey cria um relacionamento entre as tabelas.
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliza o modelo de usuário configurado no projeto.
        on_delete=models.CASCADE,  # Exclui as categorias quando o usuário é excluído.
        related_name="categorias",  # Permite acessar as categorias através do usuário.
    )

    # Armazena o nome da categoria.
    # max_length define o limite de 100 caracteres.
    nome = models.CharField(max_length=100)

    # Define se a categoria pertence a uma receita ou despesa.
    # choices limita as opções disponíveis.
    # default define despesa como valor padrão.
    tipo = models.CharField(
        max_length=10,
        choices=TIPOS,
        default="despesa",
    )

    # Armazena o limite financeiro associado à categoria.
    limite = models.DecimalField(
        max_digits=12,  # Número máximo de dígitos.
        decimal_places=2,  # Permite duas casas decimais.
        null=True,  # Permite armazenar valor nulo no banco de dados.
        blank=True,  # Permite deixar o campo vazio nos formulários.
        validators=[MinValueValidator(Decimal("0.00"))],  # Impede valores negativos.
    )

    # Classe Meta define configurações adicionais do modelo.
    class Meta:
        ordering = ["nome"]  # Organiza as categorias em ordem alfabética.

    # Define como o objeto será apresentado em textos.
    def __str__(self):
        return self.nome  # Retorna o nome da categoria.


# ==========================================================
# CLASSE GASTO
# Responsável por registrar as movimentações financeiras,
# incluindo receitas e despesas dos usuários.
# ==========================================================

class Gasto(models.Model):

    # Define os tipos de movimentações financeiras permitidos.
    TIPOS = [
        ("despesa", "Despesa"),
        ("receita", "Receita"),
    ]

    # Relaciona cada movimentação financeira a um usuário.
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliza o modelo de usuário do projeto.
        on_delete=models.CASCADE,  # Exclui os gastos quando o usuário é excluído.
        related_name="gastos",  # Permite acessar os gastos através do usuário.
    )

    # Identifica se a movimentação é uma receita ou despesa.
    tipo = models.CharField(
        max_length=10,
        choices=TIPOS,
        default="despesa",
    )

    # Relaciona a movimentação a uma categoria.
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,  # Mantém o gasto se a categoria for excluída.
        null=True,  # Permite que a categoria seja nula no banco.
        blank=True,  # Permite deixar a categoria vazia no formulário.
        related_name="gastos",  # Permite acessar as movimentações da categoria.
    )

    # Armazena o valor financeiro da movimentação.
    valor = models.DecimalField(
        max_digits=12,  # Número máximo de dígitos.
        decimal_places=2,  # Permite duas casas decimais.
        validators=[MinValueValidator(Decimal("0.01"))],  # Exige valor mínimo de R$ 0,01.
    )

    # Armazena a data em que a movimentação aconteceu.
    data = models.DateField()

    # Armazena uma descrição da movimentação.
    # Permite até 255 caracteres.
    descricao = models.CharField(max_length=255)

    # Configurações adicionais do modelo.
    class Meta:
        ordering = ["-data", "-id"]  # Exibe primeiro os registros mais recentes.
    
    # Define como a movimentação será apresentada em textos.
    def __str__(self):
        return f"{self.descricao} — {self.valor}"
        # Retorna a descrição e o valor da movimentação.
