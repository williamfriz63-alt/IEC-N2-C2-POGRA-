from datos.modelos.comentario import Comentario
from auxiliares.info_app import mensaje_error_orm


def listado_comentarios_por_noticia(id_noticia):
    try:
        return (Comentario.select()
                .where(Comentario.noticia == id_noticia)
                .order_by(Comentario.id_comentario))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def listado_comentarios_por_lector(id_lector):
    try:
        return (Comentario.select()
                .where(Comentario.lector == id_lector)
                .order_by(Comentario.id_comentario.desc()))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def comentario_por_id(id_comentario):
    try:
        return Comentario.get_or_none(Comentario.id_comentario == id_comentario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_comentario(comentario: Comentario):
    try:
        comentario.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def eliminar_comentario(comentario: Comentario):
    try:
        comentario.delete_instance()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False
