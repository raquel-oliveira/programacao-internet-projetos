from django.shortcuts import render, redirect, get_object_or_404
from .models import Celula
from django.contrib.auth.decorators import login_required

# Create your views here.
def cadastroCelula(request):
    from pessoas.models import Lider
    
    celulas = Celula.objects.all()
    lideres = Lider.objects.all()

    if request.method == 'POST':
        if bool(request.POST.get("novaCelula") == "True"):
            nome=request.POST.get("nome")
            endereco=request.POST.get("endereco")
            liderId=request.POST.get("lider")
            liderId=Lider.objects.filter(nomeUsuario__icontains=liderId).first()
            novaCelula=Celula(nome=nome, numero=1, lider=liderId, endereco=endereco)
            novaCelula.save()
        else:
            celulaId=request.POST.get("celula")
            liderId=request.POST.get("lider")
            endereco=request.POST.get("endereco")
            celulaUltima = Celula.objects.filter(id__icontains=celulaId).first()
            liderId = lideres.filter(nomeUsuario__icontains=liderId).first()
            novaCelula=Celula(nome=celulaUltima.nome, numero=celulaUltima.numero+1, lider=liderId, endereco=endereco)
            novaCelula.save()

    return render(request, 'celulas/cadastroCelula.html', {"celulas" : celulas, "lideres" : lideres})

@login_required(login_url='login')
def listarCelula(request):
    pesquisa=""
    if request.method=="POST":
        pesquisa=request.POST.get("pesquisa", "").strip()
    celulas = Celula.objects.all()
    if pesquisa: 
        celulas=Celula.objects.all().filter(nome__icontains=pesquisa)
    return render(request, 'celulas/listarCelula.html', {"celulas": celulas})

@login_required(login_url='login')
def removerCelula(request):
    if (request.method == "GET"):
        celula_id=request.GET.get("celula")
        celula=get_object_or_404(Celula, id=celula_id)
        celula.delete()
    return redirect('listarC')

@login_required(login_url='login')
def atualizarCelula(request):
    celulas = Celula.objects.order_by("nome", "numero")
    if request.method == "POST":
        nomeC = request.POST.get("nomeC")
        numeroC = request.POST.get("numeroC")
        dictCelula = {
            "nome": request.POST.get("nome"),
            "numero": request.POST.get("numero"),
            "endereco": request.POST.get("endereco"),
            "lider": request.POST.get("lider"),
        }
        dictCelula = {k: v for k, v in dictCelula.items() if v!=""}
    Celula.objects.filter(nome__icontains=nomeC, numeroC__icontains=numeroC).update(**dictCelula)

    return render(request, 'celulas/cadastroCelula.html', {"celulas" : celulas})
