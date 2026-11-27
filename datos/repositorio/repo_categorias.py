from datos.modelos.categoria import Categoria
from datos.modelos.noticia import Noticia
from datos.modelos.categoria import NoticiaCategoria
from auxiliares.info_app import mensaje_error_orm


def listado_categorias():
    try:
        return Categoria.select().order_by(Categoria.nombre)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_categoria_id(id_categoria):
    try:
        return Categoria.get_or_none(Categoria.id_categoria == id_categoria)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_categoria_nombre(nombre):
    try:
        return Categoria.select().where(Categoria.nombre.contains(nombre))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_categoria_nombre_exacto(nombre):
    try:
        return Categoria.select().where(Categoria.nombre == nombre).first()
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_categoria(categoria: Categoria):
    try:
        categoria.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def eliminar_categoria(categoria: Categoria):
    try:
        categoria.delete_instance()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def noticias_de_categoria(id_categoria):
    """Noticias publicadas asociadas a una categoría (N:M)."""
    try:
        return (Noticia.select()
                .join(NoticiaCategoria)
                .where((NoticiaCategoria.categoria == id_categoria) &
                       (Noticia.estado == 'publicada'))
                .order_by(Noticia.id_noticia.desc()))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
