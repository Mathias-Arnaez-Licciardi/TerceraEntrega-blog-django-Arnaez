# Blog de Mathias — Tercera Entrega Django

Blog desarrollado con Django siguiendo el patrón MVT (Model-View-Template).

## Tecnologías

- Python 3.10+
- Django 4.2
- SQLite (base de datos por defecto)

---

## Instalación y configuración

```bash
# 1. Clonar el repositorio
git clone <url-del-repo>
cd blog_django

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Aplicar migraciones
python manage.py makemigrations
python manage.py migrate

# 5. (Opcional) Crear superusuario para el admin
python manage.py createsuperuser

# 6. Iniciar el servidor
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

---

## Orden de prueba recomendado

### 1. Crear categorías (necesario antes de crear posts)
- Ir a: http://127.0.0.1:8000/categorias/nueva/
- Crear al menos una categoría (ej: "Python", "Django", "Web")

### 2. Crear autores (necesario antes de crear posts)
- Ir a: http://127.0.0.1:8000/autores/nuevo/
- Completar nombre, apellido y email (único por autor)

### 3. Crear posts
- Ir a: http://127.0.0.1:8000/posts/nuevo/
- Seleccionar el autor y categoría creados previamente

### 4. Ver el blog
- Home con estadísticas: http://127.0.0.1:8000/
- Lista de posts: http://127.0.0.1:8000/posts/
- Detalle de un post: hacer click en el título

### 5. Buscar posts
- Ir a: http://127.0.0.1:8000/buscar/
- Ingresar una palabra del título o contenido

---

## Estructura del proyecto

```
blog_django/
├── blog_project/           # Configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── blog/                   # App principal
│   ├── templates/
│   │   └── blog/
│   │       ├── base.html           ← Plantilla base (herencia)
│   │       ├── home.html
│   │       ├── lista_posts.html
│   │       ├── detalle_post.html
│   │       ├── form_post.html      ← Formulario Post
│   │       ├── lista_autores.html
│   │       ├── form_autor.html     ← Formulario Autor
│   │       ├── lista_categorias.html
│   │       ├── form_categoria.html ← Formulario Categoría
│   │       └── buscar.html         ← Formulario Búsqueda
│   ├── models.py           ← 3 modelos: Categoria, Autor, Post
│   ├── forms.py            ← 4 formularios
│   ├── views.py            ← Vistas (lógica)
│   ├── urls.py             ← URLs de la app
│   └── admin.py
├── manage.py
└── requirements.txt
```

---

## Modelos (models.py)

| Modelo | Campos principales |
|--------|-------------------|
| `Categoria` | nombre, descripcion |
| `Autor` | nombre, apellido, email, bio |
| `Post` | titulo, contenido, resumen, autor (FK), categoria (FK) |

## Formularios (forms.py)

| Formulario | Función |
|------------|---------|
| `CategoriaForm` | Crear categorías |
| `AutorForm` | Crear autores |
| `PostForm` | Crear posts |
| `BuscarPostForm` | Buscar posts por título o contenido |

## URLs disponibles

| URL | Descripción |
|-----|-------------|
| `/` | Home con estadísticas y últimos posts |
| `/posts/` | Lista de todos los posts |
| `/posts/<id>/` | Detalle de un post |
| `/posts/nuevo/` | Formulario para crear post |
| `/autores/` | Lista de autores |
| `/autores/nuevo/` | Formulario para crear autor |
| `/categorias/` | Lista de categorías |
| `/categorias/nueva/` | Formulario para crear categoría |
| `/buscar/` | Buscador de posts |
| `/admin/` | Panel de administración Django |

---

## Herencia de plantillas

Todas las páginas extienden `base.html` usando `{% extends 'blog/base.html' %}` y el bloque `{% block contenido %}`.
