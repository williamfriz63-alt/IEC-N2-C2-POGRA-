from datos.modelos.lector import Lector
from auxiliares.info_app import mensaje_error_orm


def listado_lectores():
    try:
        return Lector.select()
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_lector_id(id_usuario):
    try:
        return Lector.get_or_none(Lector.usuario == id_usuario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_lector(lector: Lector):
    try:
        lector.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False
