from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required

# Ajustado: Importando tudo corretamente de dentro do seu app 'core'
from core.models import LinkModel  
from core.forms import LoginForm, LinkForm  

def login(request):
    # Forma mais limpa e recomendada pelo Django para checar se o usuário já está logado
    if request.user.is_authenticated:
        return redirect("home")
        
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            auth_login(request, form.user)
            return redirect("home")
            
        # Corrigido: Agora o template vai receber os erros do formulário E o seu aviso de erro
        context = {
            'form': form,
            'acesso_negado': True
        }
        return render(request, 'login.html', context)
        
    return render(request, 'login.html', {'form': LoginForm()})

def logout(request):
    if request.method == "POST":
        auth_logout(request)
        return render(request, 'logout.html')
    return redirect("home")

@login_required
def home(request):
    # Mostra todos os links cadastrados na tela inicial
    links = LinkModel.objects.all()
    context = {'links': links}
    return render(request, 'index.html', context)

@login_required
def listar_links(request):
    links = LinkModel.objects.all()
    return render(request, 'listar_links.html', {'links': links})

@login_required
def criar_link(request):
    if request.method == 'POST':
        form = LinkForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_links')
    else:
        form = LinkForm()
    return render(request, 'criar_link.html', {'form': form})

@login_required
def editar_link(request, id):
    link = get_object_or_404(LinkModel, id=id)
    if request.method == 'POST':
        form = LinkForm(request.POST, instance=link)
        if form.is_valid():
            form.save()
            return redirect('listar_links')
    else:
        form = LinkForm(instance=link)
    return render(request, 'editar_link.html', {'form': form})

@login_required
def remover_link(request, id):
    link = get_object_or_404(LinkModel, id=id)
    if request.method == 'POST':
        link.delete()
        return redirect('listar_links')
    return render(request, 'remover_link.html', {'link': link})