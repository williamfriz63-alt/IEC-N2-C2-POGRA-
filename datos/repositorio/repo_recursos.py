from datos.modelos.recurso import Recurso
from auxiliares.info_app import mensaje_error_orm


def listado_recursos_noticia(id_noticia):
    try:
        return Recurso.select().where(Recurso.noticia == id_noticia)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def recurso_por_id(id_recurso):
    try:
        return Recurso.get_or_none(Recurso.id_recurso == id_recurso)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_recurso(recurso: Recurso):
    try:
        recurso.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def eliminar_recurso(recurso: Recurso):
    try:
        recurso.delete_instance()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False
