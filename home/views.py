from django.shortcuts import render
from .models import Categoria


def index(request):
    return render(request, 'index.html')


def categoria(request):
    categorias = Categoria.objects.all().order_by('ordem')
    return render(request, 'categoria/lista.html', {
        'categorias': categorias
    })