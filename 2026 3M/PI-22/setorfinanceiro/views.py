from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
import json

from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

from .models import Categoria, Gasto
# Tela de Login
def login(request):
    if request.method == "POST":
        usuario = request.POST.get("usuario")
        senha = request.POST.get("senha")
        
        # 1. Verifica se o usuário existe no banco
        if not User.objects.filter(username=usuario).exists():
            return render(request, "setorfinanceiro/login.html", {
                "erro": "Usuário não cadastrado. Por favor, crie uma conta antes de entrar."
            })
        
        # 2. Se existe, verifica se a senha está correta
        user = authenticate(request, username=usuario, password=senha)
        if user is not None:
            auth_login(request, user)
            return redirect("resumo")
        else:
            return render(request, "setorfinanceiro/login.html", {
                "erro": "Senha incorreta. Tente novamente."
            })

    return render(request, "setorfinanceiro/login.html")


# Tela de Cadastro
def cadastro(request):
    if request.method == "POST":
        usuario = request.POST.get("usuario")
        email = request.POST.get("email")
        senha = request.POST.get("senha")
        confirmar_senha = request.POST.get("confirmar_senha")

        if senha != confirmar_senha:
            usuarios_cadastrados = User.objects.all().order_by('-date_joined')
            return render(request, "setorfinanceiro/cadastro.html", {
                "erro": "As senhas não coincidem.",
                "usuarios": usuarios_cadastrados
            })

        if User.objects.filter(username=usuario).exists():
            usuarios_cadastrados = User.objects.all().order_by('-date_joined')
            return render(request, "setorfinanceiro/cadastro.html", {
                "erro": "Este nome de usuário já existe.",
                "usuarios": usuarios_cadastrados
            })

        # Cria o novo usuário
        user = User.objects.create_user(username=usuario, email=email, password=senha)
        user.save()

        return redirect("cadastro_confirmacao")

    # Busca todos os usuários para listar no final da página
    usuarios_cadastrados = User.objects.all().order_by('-date_joined')
    return render(request, "setorfinanceiro/cadastro.html", {"usuarios": usuarios_cadastrados})

def cadastro_confirmacao(request):
    return render(request, "setorfinanceiro/cadastro_confirmacao.html")

# Encerrar sessão
def sair(request):
    auth_logout(request)
    return redirect("login")

# Páginas Protegidas
@login_required
def setor(request):
    return render(request, "setorfinanceiro/setor.html")

@login_required
def resumo(request):
    return render(request, "setorfinanceiro/resumo.html")

@login_required
def gastos(request):
    return render(request, "setorfinanceiro/gastos.html")

@login_required
def categorias(request):
    return render(request, "setorfinanceiro/categorias.html")

@login_required
def relatorios(request):
    return render(request, "setorfinanceiro/relatorios.html")

@login_required
def receitas(request):
    return render(request, "setorfinanceiro/receitas.html")

def ler_json(request):
    try:
        dados = json.loads(request.body)
    except (ValueError, UnicodeDecodeError):
        raise ValueError("Envie os dados em formato JSON válido.")

    if not isinstance(dados, dict):
        raise ValueError("Os dados precisam ser um objeto JSON.")

    return dados


def categoria_json(categoria):
    return {
        "id": categoria.id,
        "nome": categoria.nome,
        "tipo": categoria.tipo,
        
        "limite": (
            str(categoria.limite)
            if categoria.limite is not None
            else None
        ),
    }

def gasto_json(gasto):
    return {
        "id": gasto.id,
        "tipo": gasto.tipo,
        "valor": str(gasto.valor),
        "data": gasto.data.isoformat(),
        "categoria": gasto.categoria_id,
        "descricao": gasto.descricao,
    }



# ---------- Categorias ----------

@require_http_methods(["GET", "POST"])
def api_categorias(request):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"erro": "Faça login para continuar."},
            status=401,
        )

    if request.method == "GET":
        categorias = Categoria.objects.filter(
            usuario=request.user
        )
        tipo = request.GET.get("tipo")
        if tipo in ["despesa", "receita"]:
            categorias = categorias.filter(tipo=tipo)

        return JsonResponse(
            [categoria_json(c) for c in categorias],
            safe=False,
        )

    try:
        dados = ler_json(request)

        nome = dados.get("nome")
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Informe o nome da categoria.")
        tipo = dados.get("tipo")
        if tipo not in ("receita", "despesa"):
            raise ValueError("Informe o tipo da categoria.")

        limite = dados.get("limite")
        if limite == "":
            limite = None

        categoria = Categoria(
            usuario=request.user,
            nome=nome.strip(),
            limite=limite,
            tipo=dados.get("tipo")
        )

        categoria.full_clean()
        categoria.save()

    except ValidationError as erro:
        return JsonResponse(
            {"erro": " ".join(erro.messages)},
            status=400,
        )
    except ValueError as erro:
        return JsonResponse(
            {"erro": str(erro)},
            status=400,
        )

    return JsonResponse(categoria_json(categoria), status=201)


@require_http_methods(["DELETE"])
def api_categoria_detalhe(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"erro": "Faça login para continuar."},
            status=401,
        )

    categoria = Categoria.objects.filter(
        pk=pk,
        usuario=request.user,
    ).first()

    if categoria is None:
        return JsonResponse(
            {"erro": "Categoria não ncontrada."},
            status=404,
        )

    categoria.delete()

    return JsonResponse(
        {"mensagem": "Categoria excluída."}
    )


# ---------- Gastos ----------

@require_http_methods(["GET", "POST"])
def api_gastos(request):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"erro": "Faça login para continuar."},
            status=401,
        )

    if request.method == "GET":
        gastos = Gasto.objects.filter(
            usuario=request.user,
            tipo="despesa",
        )

        return JsonResponse(
            [gasto_json(g) for g in gastos],
            safe=False,
        )

    try:
        dados = ler_json(request)

        descricao = dados.get("descricao")
        if not isinstance(descricao, str) or not descricao.strip():
            raise ValueError("Informe a descrição.")

        categoria_id = dados.get("categoria")

        if (
            isinstance(categoria_id, bool)
            or not isinstance(categoria_id, (int, str))
            or not str(categoria_id).isdigit()
        ):
            raise ValueError("Escolha uma categoria válida.")

        categoria = Categoria.objects.filter(
            pk=int(categoria_id),
            usuario=request.user,
        ).first()

        if categoria is None:
            raise ValueError("Categoria inválida para este usuário.")
        if categoria.tipo != "despesa":
            raise ValueError("A categoria selecionada não é uma despesa.")
       
        gasto = Gasto(
            usuario=request.user,
            categoria=categoria,
            tipo="despesa",
            valor=dados.get("valor"),
            data=dados.get("data"),
            descricao=descricao.strip(),
        )

        gasto.full_clean()
        gasto.save()

    except ValidationError as erro:
        return JsonResponse(
            {"erro": " ".join(erro.messages)},
            status=400,
        )
    except ValueError as erro:
        return JsonResponse(
            {"erro": str(erro)},
            status=400,
        )

    return JsonResponse(gasto_json(gasto), status=201)


@require_http_methods(["DELETE"])
def api_gasto_detalhe(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"erro": "Faça login para continuar."},
            status=401,
        )

    gasto = Gasto.objects.filter(
        pk=pk,
        usuario=request.user,
        tipo="despesa"
    ).first()

    if gasto is None:
        return JsonResponse(
            {"erro": "Gasto não encontrado."},
            status=404,
        )

    gasto.delete()

    return JsonResponse(
        {"mensagem": "Gasto excluído."}
    )
# ---------- Receitas ----------

@require_http_methods(["GET", "POST"])
def api_receitas(request):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"erro": "Faça login para continuar."},
            status=401,
        )

    if request.method == "GET":
        receitas = Gasto.objects.filter(
            usuario=request.user,
            tipo="receita",
        )

        return JsonResponse(
            [gasto_json(receita) for receita in receitas],
            safe=False,
        )

    try:
        dados = ler_json(request)

        descricao = dados.get("descricao")

        if not isinstance(descricao, str) or not descricao.strip():
            raise ValueError("Informe a descrição da receita.")

        categoria_id = dados.get("categoria")

        if (
            isinstance(categoria_id, bool)
            or not isinstance(categoria_id, (int, str))
            or not str(categoria_id).isdigit()
        ):
            raise ValueError("Escolha uma categoria válida.")

        categoria = Categoria.objects.filter(
            pk=int(categoria_id),
            usuario=request.user,
        ).first()

        if categoria is None:
            raise ValueError("Categoria inválida para este usuário.")
        if categoria.tipo != "receita":
            raise ValueError("A categoria selecionada não é uma receita.")

        receita = Gasto(
            usuario=request.user,
            tipo="receita",
            categoria=categoria,
            valor=dados.get("valor"),
            data=dados.get("data"),
            descricao=descricao.strip(),
        )

        receita.full_clean()
        receita.save()

    except ValidationError as erro:
        return JsonResponse(
            {"erro": " ".join(erro.messages)},
            status=400,
        )

    except ValueError as erro:
        return JsonResponse(
            {"erro": str(erro)},
            status=400,
        )

    return JsonResponse(
        gasto_json(receita),
        status=201,
    )


@require_http_methods(["DELETE"])
def api_receita_detalhe(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"erro": "Faça login para continuar."},
            status=401,
        )

    receita = Gasto.objects.filter(
        pk=pk,
        usuario=request.user,
        tipo="receita",
    ).first()

    if receita is None:
        return JsonResponse(
            {"erro": "Receita não encontrada."},
            status=404,
        )

    receita.delete()

    return JsonResponse(
        {"mensagem": "Receita excluída."}
    )