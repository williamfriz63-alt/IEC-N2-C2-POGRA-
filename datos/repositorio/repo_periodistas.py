from datos.modelos.periodista import Periodista
from auxiliares.info_app import mensaje_error_orm


def listado_periodistas():
    try:
        return Periodista.select()
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_periodista_id(id_usuario):
    try:
        return Periodista.get_or_none(Periodista.usuario == id_usuario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_periodista_rut(rut):
    try:
        return Periodista.select().where(Periodista.rut == rut).first()
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_periodista(periodista: Periodista):
    """Actualiza un periodista existente (la creación va por repo_usuarios)."""
    try:
        periodista.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False
