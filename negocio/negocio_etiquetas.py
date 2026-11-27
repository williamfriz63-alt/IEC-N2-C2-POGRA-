from prettytable import PrettyTable

from auxiliares.info_app import mensaje_error
from datos.modelos.etiqueta import Etiqueta
from datos.repositorio.repo_etiquetas import (
    listado_etiquetas, obtener_etiqueta_id, obtener_etiqueta_nombre_exacto,
    guardar_etiqueta, eliminar_etiqueta as repo_eliminar, noticias_de_etiqueta)


def lista_etiquetas(tabla: PrettyTable):
    try:
        tabla.field_names = ['Id', 'Nombre']
        etiquetas = listado_etiquetas()
        if etiquetas is not None:
            for etiqueta in etiquetas:
                tabla.add_row([etiqueta.id_etiqueta, etiqueta.nombre])
    except Exception as error:
        print(f'{mensaje_error}{error}')
    return tabla


def crear_etiqueta(nombre):
    if obtener_etiqueta_nombre_exacto(nombre):
        return False, 'Ya existe una etiqueta con ese nombre.'
    if guardar_etiqueta(Etiqueta(nombre=nombre)):
        return True, f'Etiqueta "{nombre}" creada con éxito.'
    return False, 'No fue posible crear la etiqueta.'


def actualizar_etiqueta(id_etiqueta, nombre):
    etiqueta = obtener_etiqueta_id(id_etiqueta)
    if etiqueta is None:
        return False, 'Etiqueta no encontrada.'
    if nombre and nombre != etiqueta.nombre:
        if obtener_etiqueta_nombre_exacto(nombre):
            return False, 'Ya existe otra etiqueta con ese nombre.'
        etiqueta.nombre = nombre
    if guardar_etiqueta(etiqueta):
        return True, 'Etiqueta actualizada con éxito.'
    return False, 'No fue posible actualizar la etiqueta.'


def eliminar_etiqueta(id_etiqueta):
    etiqueta = obtener_etiqueta_id(id_etiqueta)
    if etiqueta is None:
        return False, 'Etiqueta no encontrada.'
    nombre = etiqueta.nombre
    if repo_eliminar(etiqueta):
        return True, f'Etiqueta "{nombre}" eliminada (se quitó de las noticias asociadas).'
    return False, 'No fue posible eliminar la etiqueta.'


def existe_etiqueta(id_etiqueta):
    etiqueta = obtener_etiqueta_id(id_etiqueta)
    return etiqueta.nombre if etiqueta else None


def lista_noticias_etiqueta(tabla: PrettyTable, id_etiqueta):
    tabla.field_names = ['Id', 'Título', 'Fecha publicación']
    noticias = noticias_de_etiqueta(id_etiqueta)
    if noticias is not None:
        for noticia in noticias:
            tabla.add_row([noticia.id_noticia, noticia.titulo,
                           noticia.fecha_publicacion])
    return tabla
