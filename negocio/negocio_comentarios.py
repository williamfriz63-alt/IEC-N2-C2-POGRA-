from datetime import date

from prettytable import PrettyTable

from auxiliares.info_app import mensaje_error, estado_publicada
from datos.modelos.comentario import Comentario
from datos.repositorio.repo_comentarios import (
    listado_comentarios_por_noticia, listado_comentarios_por_lector,
    comentario_por_id, guardar_comentario, eliminar_comentario as repo_eliminar)
from datos.repositorio.repo_noticias import noticia_por_id
from negocio.negocio_sesion import id_usuario_actual, es_lector


def lista_comentarios_noticia(tabla: PrettyTable, id_noticia):
    try:
        tabla.field_names = ['Id', 'Lector', 'Fecha', 'Comentario']
        comentarios = listado_comentarios_por_noticia(id_noticia)
        if comentarios is not None:
            for comentario in comentarios:
                tabla.add_row([comentario.id_comentario,
                               comentario.lector.usuario.nombre,
                               comentario.fecha, comentario.contenido])
    except Exception as error:
        print(f'{mensaje_error}{error}')
    return tabla


def lista_mis_comentarios(tabla: PrettyTable):
    try:
        tabla.field_names = ['Id', 'Noticia', 'Fecha', 'Comentario']
        comentarios = listado_comentarios_por_lector(id_usuario_actual())
        if comentarios is not None:
            for comentario in comentarios:
                tabla.add_row([comentario.id_comentario,
                               comentario.noticia.titulo,
                               comentario.fecha, comentario.contenido])
    except Exception as error:
        print(f'{mensaje_error}{error}')
    return tabla


def comentar_noticia(id_noticia, texto):
    if not es_lector():
        return False, 'Solo los lectores pueden comentar noticias.'
    noticia = noticia_por_id(id_noticia)
    if noticia is None or noticia.estado != estado_publicada:
        return False, 'La noticia no existe o no está publicada.'
    comentario = Comentario(contenido=texto, fecha=date.today())
    comentario.lector = id_usuario_actual()
    comentario.noticia = id_noticia
    if guardar_comentario(comentario):
        return True, 'Comentario publicado con éxito.'
    return False, 'No fue posible publicar el comentario.'


def _comentario_propio(id_comentario):
    comentario = comentario_por_id(id_comentario)
    if comentario is None:
        return None, 'Comentario no encontrado.'
    if comentario.lector_id != id_usuario_actual():
        return None, 'Solo puede modificar sus propios comentarios.'
    return comentario, ''


def editar_comentario(id_comentario, texto):
    comentario, mensaje = _comentario_propio(id_comentario)
    if comentario is None:
        return False, mensaje
    comentario.contenido = texto
    if guardar_comentario(comentario):
        return True, 'Comentario actualizado con éxito.'
    return False, 'No fue posible actualizar el comentario.'


def eliminar_comentario(id_comentario):
    comentario, mensaje = _comentario_propio(id_comentario)
    if comentario is None:
        return False, mensaje
    if repo_eliminar(comentario):
        return True, 'Comentario eliminado con éxito.'
    return False, 'No fue posible eliminar el comentario.'
