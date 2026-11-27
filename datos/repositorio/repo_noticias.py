from datos.modelos.noticia import Noticia
from datos.modelos.categoria import Categoria
from datos.modelos.etiqueta import Etiqueta
from datos.modelos.categoria import NoticiaCategoria
from datos.modelos.etiqueta import NoticiaEtiqueta
from auxiliares.info_app import mensaje_error_orm


def listado_noticias_publicadas():
    try:
        return (Noticia.select()
                .where(Noticia.estado == 'publicada')
                .order_by(Noticia.fecha_publicacion.desc(), Noticia.id_noticia.desc()))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def listado_noticias_periodista(id_periodista):
    """Todas las noticias del periodista, sin importar su estado."""
    try:
        return (Noticia.select()
                .where(Noticia.periodista == id_periodista)
                .order_by(Noticia.id_noticia.desc()))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def noticia_por_id(id_noticia):
    try:
        return Noticia.get_or_none(Noticia.id_noticia == id_noticia)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def noticia_por_titulo(titulo, solo_publicadas=True):
    try:
        consulta = Noticia.select().where(Noticia.titulo.contains(titulo))
        if solo_publicadas:
            consulta = consulta.where(Noticia.estado == 'publicada')
        return consulta.order_by(Noticia.id_noticia.desc())
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_noticia(noticia: Noticia):
    """Inserta o actualiza una noticia con save()."""
    try:
        noticia.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def eliminar_noticia(noticia: Noticia):
    """Las filas hijas (comentarios, recursos, relaciones) caen por ON DELETE CASCADE."""
    try:
        noticia.delete_instance()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def incrementar_visitas(id_noticia):
    try:
        Noticia.update(visitas=Noticia.visitas + 1).where(
            Noticia.id_noticia == id_noticia).execute()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


# ---------- relaciones N:M ----------

def categorias_de_noticia(id_noticia):
    try:
        return (Categoria.select()
                .join(NoticiaCategoria)
                .where(NoticiaCategoria.noticia == id_noticia))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def etiquetas_de_noticia(id_noticia):
    try:
        return (Etiqueta.select()
                .join(NoticiaEtiqueta)
                .where(NoticiaEtiqueta.noticia == id_noticia))
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def asociar_categoria(id_noticia, id_categoria):
    """Retorna True si se creó la relación, False si ya existía o hubo error."""
    try:
        _, creada = NoticiaCategoria.get_or_create(
            noticia=id_noticia, categoria=id_categoria)
        return creada
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def asociar_etiqueta(id_noticia, id_etiqueta):
    try:
        _, creada = NoticiaEtiqueta.get_or_create(
            noticia=id_noticia, etiqueta=id_etiqueta)
        return creada
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False
