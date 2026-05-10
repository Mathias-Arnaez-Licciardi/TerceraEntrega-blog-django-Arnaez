from django.contrib import admin
from .models import Categoria, Autor, Post


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'descripcion', 'creada_en']
    search_fields = ['nombre']


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'email', 'creado_en']
    search_fields = ['nombre', 'apellido', 'email']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'categoria', 'publicado_en']
    list_filter = ['categoria', 'autor']
    search_fields = ['titulo', 'contenido']
