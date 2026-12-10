from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Membro, Lider, Pastor, Administrador, Usuario
from celulas.models import Celula
from django.contrib.auth.models import User

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        nomeUsuario=request.POST.get("usuario").strip()
        senha=request.POST.get("senha").strip()

        usuario = authenticate(request, username=nomeUsuario, password=senha)

        if usuario is not None:
            login(request, usuario)
            return redirect('dashboard')

    return render(request, 'pessoas/login.html')

@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'pessoas/dashboard.html')

@login_required(login_url='login')
def cadastroPessoa(request):
    celulas = Celula.objects.order_by("nome", "numero")

    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento")
        batizado = request.POST.get("batizado")
        if batizado == "sim":
            batizado = True
        else:
            batizado = False
        conversao = request.POST.get("conversao") or None
        congregacao = request.POST.get("congregacao")
        celula = request.POST.get("celula")
        dataCelula=request.POST.get("dataCelula") or None
        endereco = request.POST.get("endereco")
        numero = request.POST.get("numero")
        frequencia=0
        celula = Celula.objects.filter(nome__icontains=celula).first()

        Membro.objects.create(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, endereco=endereco, telefone=numero)
        
    return render(request, 'pessoas/cadastroMembro.html', {"celulas" : celulas})

@login_required(login_url='login')
def cadastroLP(request):
    if not request.user.is_authenticated:
        return redirect()
    celulas = Celula.objects.order_by("nome", "numero")
    def limparData(data):
        return data if data else None

    if request.method == 'POST':
        nome=request.POST.get("nome")
        dataNascimento=request.POST.get("dataNascimento") or None
        batizado = request.POST.get("batizado")
        if batizado == "sim":
            batizado = True
        else:
            batizado = False
        conversao = limparData(request.POST.get("conversao"))
        congregacao = request.POST.get("congregacao")
        celula = request.POST.get("celula")
        dataCelula=limparData(request.POST.get("dataCelula")) or None
        endereco = request.POST.get("endereco")
        numero = request.POST.get("numero") or None
        nomeUsuario=request.POST.get("nomeUsuario")
        senha=request.POST.get("senha")
        frequencia=0
        celula = Celula.objects.filter(nome__icontains=celula).first()
        cargo = request.POST.get("cargo")
        if not Administrador.objects.filter(nomeUsuario__icontains=nomeUsuario).exists() and not Lider.objects.filter(nomeUsuario__icontains=nomeUsuario).exists() and not Pastor.objects.filter(nomeUsuario__icontains=nomeUsuario).exists():
            if cargo == "lider":
                Lider.objects.create(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, conversao=conversao, endereco=endereco, telefone=numero, nomeUsuario=nomeUsuario, senha=senha)
                User.objects.create_user(username=nomeUsuario, password=senha)
            
            else:
                Pastor.objects.create(nome=nome, dataNascimento=dataNascimento, batizado=batizado, congregacao=congregacao, celula=celula, dataCelula=dataCelula, frequencia=frequencia, conversao=conversao, endereco=endereco, telefone=numero, nomeUsuario=nomeUsuario, senha=senha)
                User.objects.create_superuser(username=nomeUsuario, password=senha)
        else:
            print("Já tem alguém com o mesmo nome de usuário")
        
    return render(request, 'pessoas/cadastroLP.html', {"celulas" : celulas})

@login_required(login_url='login')
def removerMembro(request):
    if (request.method == "GET"):
        membro_id=request.GET.get("membro")
        membro=get_object_or_404(Membro, id=membro_id)
        membro.delete()
    return redirect('listarM')

@login_required(login_url='login')
def removerLP(request):
    if request.method == "GET":
        pessoa_id=request.GET.get("pessoa_id")
        cargo=request.GET.get("cargo")
        if cargo == "Lider":
            lider = get_object_or_404(Lider, id=pessoa_id)
            lider.delete()
        elif cargo == "Pastor":
            pastor = get_object_or_404(Pastor, id=pessoa_id)
            pastor.delete()
    return redirect('listarLP')

@login_required(login_url='login')
def atualizarMembro(request):
    celulas = Celula.objects.order_by("nome", "numero")
    if request.method == "POST":
        nomeP = request.POST.get("nomeP")
        dataNascimentoP = request.POST.get("dataNascimentoP")
        dictMembro = {
            "nome": request.POST.get("nome"),
            "dataNascimento": request.POST.get("dataNascimento"),
            "batizado": True if request.POST.get("batizado") == "sim" else False,
            "conversao": request.POST.get("conversao"),
            "congregacao": request.POST.get("congregacao"),
            "celula": Celula.objects.filter(nome__icontains=request.POST.get("celula")).first(),
            "dataCelula": request.POST.get("dataCelula"),
            "endereco": request.POST.get("endereco"),
            "numero": request.POST.get("numero")
        }
        dictMembro = {k: v for k, v in dictMembro.items() if v!=""}
    Membro.objects.filter(nome__icontains=nomeP, dataNascimento__icontains=dataNascimentoP).update(**dictMembro)

    return render(request, 'pessoas/cadastroPessoa.html', {"celulas" : celulas})

@login_required(login_url='login')
def atualizarLP(request):
    celulas = Celula.objects.order_by("nome", "numero")
    if request.method == "POST":
        nomeP = request.POST.get("nomeP")
        dataNascimentoP = request.POST.get("dataNascimentoP")
        cargo = request.POST.get("cargo")
        dictP = {
            "nome": request.POST.get("nome"),
            "dataNascimento": request.POST.get("dataNascimento"),
            "batizado": True if request.POST.get("batizado") == "sim" else False,
            "conversao": request.POST.get("conversao"),
            "congregacao": request.POST.get("congregacao"),
            "celula": Celula.objects.filter(nome__icontains=request.POST.get("celula")).first(),
            "dataCelula": request.POST.get("dataCelula"),
            "endereco": request.POST.get("endereco"),
            "numero": request.POST.get("numero"),
            "nomeUsuario": request.POST.get("nomesuario"),
            "senha": request.POST.get("senha")
        }

        if cargo == "Lider":
            dictLider = {k: v for k, v in dictP.items() if v!=""}
            Lider.objects.filter(nome__icontains=nomeP, dataNascimento__icontains=dataNascimentoP).update(**dictLider)
        else:
            dictPastor = {k: v for k, v in dictP.items() if v!=""}
            Pastor.objects.filter(nome__icontains=nomeP, dataNascimento__icontains=dataNascimentoP).update(**dictPastor)
    return render(request, 'pessoas/cadastroLP.html', {"celulas" : celulas})

@login_required(login_url='login')
def listarMembros(request):
    pesquisa=""
    if request.method=="POST":
        pesquisa=request.POST.get("pesquisa", "").strip()
    membros = Membro.objects.all().exclude(lider__isnull=False).exclude(pastor__isnull=False)
    if pesquisa: 
        membros=Membro.objects.all().filter(nome__icontains=pesquisa).exclude(lider__isnull=False).exclude(pastor__isnull=False)
    return render(request, 'pessoas/listarMembro.html', {"membros": membros})

@login_required(login_url='login')
def listarLP(request):
    pesquisa=""
    if request.method=="POST":
        pesquisa=request.POST.get("pesquisa", "").strip()
    lideres=Lider.objects.all()
    pastores=Pastor.objects.all()
    if pesquisa:
        lideres=Lider.objects.all().filter(nome__icontains=pesquisa)
        pastores=Pastor.objects.all().filter(nome__icontains=pesquisa)
    return render(request, 'pessoas/listarLP.html', {"lideres": lideres, "pastores": pastores})