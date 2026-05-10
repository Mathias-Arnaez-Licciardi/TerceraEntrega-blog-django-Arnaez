from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Post, Autor, Categoria
from .forms import PostForm, AutorForm, CategoriaForm, BuscarPostForm


# ───── HOME ─────
def home(request):
    posts = Post.objects.all()[:6]
    total_posts = Post.objects.count()
    total_autores = Autor.objects.count()
    total_categorias = Categoria.objects.count()
    context = {
        'posts': posts,
        'total_posts': total_posts,
        'total_autores': total_autores,
        'total_categorias': total_categorias,
    }
    return render(request, 'blog/home.html', context)


# ───── POSTS ─────
def lista_posts(request):
    posts = Post.objects.select_related('autor', 'categoria').all()
    return render(request, 'blog/lista_posts.html', {'posts': posts})


def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/detalle_post.html', {'post': post})


def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save()
            messages.success(request, f'¡Post "{post.titulo}" creado correctamente!')
            return redirect('lista_posts')
    else:
        form = PostForm()
    return render(request, 'blog/form_post.html', {'form': form, 'titulo_pagina': 'Nuevo Post'})


# ───── AUTORES ─────
def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, 'blog/lista_autores.html', {'autores': autores})


def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            autor = form.save()
            messages.success(request, f'¡Autor "{autor.nombre_completo()}" creado correctamente!')
            return redirect('lista_autores')
    else:
        form = AutorForm()
    return render(request, 'blog/form_autor.html', {'form': form, 'titulo_pagina': 'Nuevo Autor'})


# ───── CATEGORÍAS ─────
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'blog/lista_categorias.html', {'categorias': categorias})


def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            cat = form.save()
            messages.success(request, f'¡Categoría "{cat.nombre}" creada correctamente!')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'blog/form_categoria.html', {'form': form, 'titulo_pagina': 'Nueva Categoría'})


# ───── BÚSQUEDA ─────
def buscar_posts(request):
    form = BuscarPostForm(request.GET)
    resultados = []
    consulta = ''

    if form.is_valid():
        consulta = form.cleaned_data.get('consulta', '')
        if consulta:
            resultados = Post.objects.filter(
                titulo__icontains=consulta
            ) | Post.objects.filter(
                contenido__icontains=consulta
            )
            resultados = resultados.distinct().select_related('autor', 'categoria')

    context = {
        'form': form,
        'resultados': resultados,
        'consulta': consulta,
    }
    return render(request, 'blog/buscar.html', context)
