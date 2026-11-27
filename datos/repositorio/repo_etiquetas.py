from datos.modelos.etiqueta import Etiqueta
from datos.modelos.noticia import Noticia
from datos.modelos.etiqueta import NoticiaEtiqueta
from auxiliares.info_app import mensaje_error_orm


def listado_etiquetas():
    try:
        return Etiqueta.select().order_by(Etiqueta.nombre)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_etiqueta_id(id_etiqueta):
    try:
        return Etiqueta.get_or_none(Etiqueta.id_etiqueta == id_etiqueta)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_etiqueta_nombre_exacto(nombre):
    try:
        return Etiqueta.select().where(Etiqueta.nombre == nombre).first()
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_etiqueta(etiqueta: Etiqueta):
    try:
        etiqueta.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def eliminar_etiqueta(etiqueta: Etiqueta):
    try:
        etiqueta.delete_instance()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def noticias_de_etiqueta(id_etiqueta):
    """Noticias publicadas asociadas a una etiqueta (N:M)."""
    try:
        return (Noticia.select()
                .join(NoticiaEtiqueta)
                .where((NoticiaEtiqueta.etiqueta == id_etiqueta) &
                       (Noticia.estado == 'publicada'))
                .order_by(Noticia.id_noticia.desc()))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
