
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import *
from .forms import *


def index(request):
    return render(request, 'index.html')


def categoria(request):
    contexto = {
        'lista': Categoria.objects.all().order_by('-id'),
    }
    return render(request, 'categoria/lista.html', contexto)


def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('categoria')
    else:
        form = CategoriaForm()

    contexto = {
        'form': form,
    }
    return render(request, 'categoria/formulario.html', contexto)


def editar_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)
    if request.method == 'POST':
        
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            categoria = form.save() # save retorna o objeto salvo
            return redirect('categoria') # redireciona para a listagem
    else:
         form = CategoriaForm(instance=categoria)
    return render(request, 'categoria/formulario.html', {'form': form,})


def remover_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)

    if request.method == 'POST':
        categoria.delete()
        return redirect('categoria')

    return render(request, 'categoria/remover.html', {
        'categoria': categoria,
    })

def detalhes_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)

    contexto = {
        'categoria': categoria,
    }

    return render(request, 'categoria/detalhes.html', contexto)
