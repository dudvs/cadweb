from django.shortcuts import render, redirect

from .models import *
from .forms import *


def index(request):
    return render(request, 'index.html')


def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('categoria')
    else:
        form = CategoriaForm()

    contexto = {
        'form': form,
    }
    return render(request, 'categoria/formulario.html', contexto)



def form_categoria(request):
    form = CategoriaForm()
    contexto = {
        'form': form,
    }
    return render(request, 'categoria/formulario.html', contexto)
