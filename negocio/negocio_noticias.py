from datetime import date

from prettytable import PrettyTable

from auxiliares.info_app import (
    mensaje_error, estado_borrador, estado_publicada, transiciones_estado)
from datos.modelos.noticia import Noticia
from datos.modelos.recurso import Recurso
from datos.repositorio.repo_noticias import (
    listado_noticias_publicadas, listado_noticias_periodista, noticia_por_id,
    noticia_por_titulo, guardar_noticia, eliminar_noticia as repo_eliminar,
    incrementar_visitas, categorias_de_noticia, etiquetas_de_noticia,
    asociar_categoria, asociar_etiqueta)
from datos.repositorio.repo_categorias import obtener_categoria_id
from datos.repositorio.repo_etiquetas import obtener_etiqueta_id
from datos.repositorio.repo_recursos import listado_recursos_noticia, guardar_recurso
from negocio.negocio_sesion import id_usuario_actual, es_periodista, es_lector

COLUMNAS = ['Id', 'Título', 'Autor', 'Publicación', 'Estado', 'Visitas']


def _llenar_tabla(tabla: PrettyTable, noticias):
    tabla.field_names = COLUMNAS
    if noticias is not None:
        for noticia in noticias:
            tabla.add_row([noticia.id_noticia, noticia.titulo,
                           noticia.periodista.usuario.nombre,
                           noticia.fecha_publicacion or '-', noticia.estado,
                           noticia.visitas])
    return tabla


def lista_noticias_publicadas(tabla: PrettyTable):
    try:
        return _llenar_tabla(tabla, listado_noticias_publicadas())
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return tabla


def lista_mis_noticias(tabla: PrettyTable):
    try:
        return _llenar_tabla(tabla, listado_noticias_periodista(id_usuario_actual()))
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return tabla


def buscar_noticias_titulo(tabla: PrettyTable, titulo):
    try:
        return _llenar_tabla(tabla, noticia_por_titulo(titulo, solo_publicadas=True))
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return tabla


def _noticia_propia(id_noticia):
    """Obtiene una noticia verificando que pertenezca al periodista en sesión."""
    if not es_periodista():
        return None, 'Solo los periodistas pueden realizar esta acción.'
    noticia = noticia_por_id(id_noticia)
    if noticia is None:
        return None, 'Noticia no encontrada.'
    if noticia.periodista_id != id_usuario_actual():
        return None, 'Solo puede modificar noticias redactadas por usted.'
    return noticia, ''


def detalle_noticia(id_noticia):
    """Retorna (dict, mensaje). Los lectores solo ven noticias publicadas y
    cada lectura suma una visita."""
    noticia = noticia_por_id(id_noticia)
    if noticia is None:
        return None, 'Noticia no encontrada.'
    if noticia.estado != estado_publicada and noticia.periodista_id != id_usuario_actual():
        return None, 'La noticia no está disponible.'
    if es_lector() and noticia.estado == estado_publicada:
        incrementar_visitas(id_noticia)
        noticia.visitas += 1

    categorias = categorias_de_noticia(id_noticia) or []
    etiquetas = etiquetas_de_noticia(id_noticia) or []
    recursos = listado_recursos_noticia(id_noticia) or []
    return {
        'id': noticia.id_noticia,
        'titulo': noticia.titulo,
        'autor': noticia.periodista.usuario.nombre,
        'resumen': noticia.resumen,
        'contenido': noticia.contenido,
        'fecha_creacion': noticia.fecha_creacion,
        'fecha_publicacion': noticia.fecha_publicacion,
        'estado': noticia.estado,
        'visitas': noticia.visitas,
        'categorias': [c.nombre for c in categorias],
        'etiquetas': [e.nombre for e in etiquetas],
        'recursos': [f'{r.tipo}: {r.url}' for r in recursos],
    }, ''


def crear_noticia(titulo, contenido, resumen):
    if not es_periodista():
        return False, 'Solo los periodistas pueden crear noticias.'
    noticia = Noticia(titulo=titulo, contenido=contenido,
                      resumen=resumen or None, fecha_creacion=date.today(),
                      estado=estado_borrador, visitas=0)
    noticia.periodista = id_usuario_actual()
    if guardar_noticia(noticia):
        return True, f'Noticia creada en estado borrador. Id: {noticia.id_noticia}'
    return False, 'No fue posible crear la noticia.'


def actualizar_noticia(id_noticia, titulo, contenido, resumen):
    """Campos vacíos conservan el valor actual."""
    noticia, mensaje = _noticia_propia(id_noticia)
    if noticia is None:
        return False, mensaje
    if titulo:
        noticia.titulo = titulo
    if contenido:
        noticia.contenido = contenido
    if resumen:
        noticia.resumen = resumen
    if guardar_noticia(noticia):
        return True, 'Noticia actualizada con éxito.'
    return False, 'No fue posible actualizar la noticia.'


def estados_siguientes(id_noticia):
    """Estados a los que puede pasar la noticia (regla de negocio)."""
    noticia, _ = _noticia_propia(id_noticia)
    if noticia is None:
        return None
    return transiciones_estado.get(noticia.estado, [])


def cambiar_estado_noticia(id_noticia, nuevo_estado):
    """Aplica el flujo borrador -> en_revision -> publicada -> archivada."""
    noticia, mensaje = _noticia_propia(id_noticia)
    if noticia is None:
        return False, mensaje
    permitidos = transiciones_estado.get(noticia.estado, [])
    if nuevo_estado not in permitidos:
        return False, (f'No se puede pasar de "{noticia.estado}" a "{nuevo_estado}". '
                       f'Permitidos: {", ".join(permitidos)}.')
    noticia.estado = nuevo_estado
    if nuevo_estado == estado_publicada:
        noticia.fecha_publicacion = date.today()
    elif nuevo_estado == estado_borrador:
        noticia.fecha_publicacion = None
    if guardar_noticia(noticia):
        return True, f'La noticia ahora está en estado "{nuevo_estado}".'
    return False, 'No fue posible cambiar el estado.'


def eliminar_noticia(id_noticia):
    noticia, mensaje = _noticia_propia(id_noticia)
    if noticia is None:
        return False, mensaje
    if noticia.estado == estado_publicada:
        return False, 'No se puede eliminar una noticia publicada; archívela primero.'
    if repo_eliminar(noticia):
        return True, 'Noticia eliminada con éxito.'
    return False, 'No fue posible eliminar la noticia.'


def agregar_categoria_a_noticia(id_noticia, id_categoria):
    noticia, mensaje = _noticia_propia(id_noticia)
    if noticia is None:
        return False, mensaje
    if obtener_categoria_id(id_categoria) is None:
        return False, 'Categoría no encontrada.'
    if asociar_categoria(id_noticia, id_categoria):
        return True, 'Categoría agregada a la noticia.'
    return False, 'La categoría ya estaba asociada a la noticia.'


def agregar_etiqueta_a_noticia(id_noticia, id_etiqueta):
    noticia, mensaje = _noticia_propia(id_noticia)
    if noticia is None:
        return False, mensaje
    if obtener_etiqueta_id(id_etiqueta) is None:
        return False, 'Etiqueta no encontrada.'
    if asociar_etiqueta(id_noticia, id_etiqueta):
        return True, 'Etiqueta agregada a la noticia.'
    return False, 'La etiqueta ya estaba asociada a la noticia.'


def adjuntar_recurso(id_noticia, url, tipo):
    noticia, mensaje = _noticia_propia(id_noticia)
    if noticia is None:
        return False, mensaje
    recurso = Recurso(url=url, tipo=tipo)
    recurso.noticia = id_noticia
    if guardar_recurso(recurso):
        return True, 'Recurso adjuntado a la noticia.'
    return False, 'No fue posible adjuntar el recurso.'
