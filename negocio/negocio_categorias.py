from prettytable import PrettyTable

from auxiliares.info_app import mensaje_error
from datos.modelos.categoria import Categoria
from datos.repositorio.repo_categorias import (
    listado_categorias, obtener_categoria_id, obtener_categoria_nombre,
    obtener_categoria_nombre_exacto, guardar_categoria, eliminar_categoria as repo_eliminar,
    noticias_de_categoria)


def lista_categorias(tabla: PrettyTable):
    try:
        tabla.field_names = ['Id', 'Nombre', 'Descripción']
        categorias = listado_categorias()
        if categorias is not None:
            for categoria in categorias:
                tabla.add_row([categoria.id_categoria, categoria.nombre,
                               categoria.descripcion or ''])
    except Exception as error:
        print(f'{mensaje_error}{error}')
    return tabla


def buscar_categorias_nombre(tabla: PrettyTable, nombre):
    """Retorna (tabla, cantidad_encontrada)."""
    tabla.field_names = ['Id', 'Nombre', 'Descripción']
    encontradas = 0
    categorias = obtener_categoria_nombre(nombre)
    if categorias is not None:
        for categoria in categorias:
            tabla.add_row([categoria.id_categoria, categoria.nombre,
                           categoria.descripcion or ''])
            encontradas += 1
    return tabla, encontradas


def crear_categoria(nombre, descripcion):
    if obtener_categoria_nombre_exacto(nombre):
        return False, 'Ya existe una categoría con ese nombre.'
    categoria = Categoria(nombre=nombre, descripcion=descripcion or None)
    if guardar_categoria(categoria):
        return True, f'Categoría "{nombre}" creada con éxito.'
    return False, 'No fue posible crear la categoría.'


def actualizar_categoria(id_categoria, nombre, descripcion):
    """Campos vacíos conservan el valor actual."""
    categoria = obtener_categoria_id(id_categoria)
    if categoria is None:
        return False, 'Categoría no encontrada.'
    if nombre and nombre != categoria.nombre:
        if obtener_categoria_nombre_exacto(nombre):
            return False, 'Ya existe otra categoría con ese nombre.'
        categoria.nombre = nombre
    if descripcion:
        categoria.descripcion = descripcion
    if guardar_categoria(categoria):
        return True, 'Categoría actualizada con éxito.'
    return False, 'No fue posible actualizar la categoría.'


def eliminar_categoria(id_categoria):
    categoria = obtener_categoria_id(id_categoria)
    if categoria is None:
        return False, 'Categoría no encontrada.'
    nombre = categoria.nombre
    if repo_eliminar(categoria):
        return True, f'Categoría "{nombre}" eliminada (se quitó de las noticias asociadas).'
    return False, 'No fue posible eliminar la categoría.'


def existe_categoria(id_categoria):
    categoria = obtener_categoria_id(id_categoria)
    return categoria.nombre if categoria else None


def lista_noticias_categoria(tabla: PrettyTable, id_categoria):
    tabla.field_names = ['Id', 'Título', 'Fecha publicación']
    noticias = noticias_de_categoria(id_categoria)
    if noticias is not None:
        for noticia in noticias:
            tabla.add_row([noticia.id_noticia, noticia.titulo,
                           noticia.fecha_publicacion])
    return tabla
