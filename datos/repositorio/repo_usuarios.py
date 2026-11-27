from datos.modelos.models import database
from datos.modelos.usuario import Usuario
from auxiliares.info_app import mensaje_error_orm


def listado_usuarios():
    try:
        return Usuario.select().order_by(Usuario.id_usuario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def listado_usuarios_habilitados():
    try:
        return Usuario.select().where(Usuario.habilitado == True).order_by(Usuario.id_usuario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def listado_usuarios_deshabilitados():
    try:
        return Usuario.select().where(Usuario.habilitado == False).order_by(Usuario.id_usuario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_usuario_correo(email):
    try:
        return Usuario.select().where(Usuario.email == email).first()
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def obtener_usuario_id(id_usuario):
    try:
        return Usuario.get_or_none(Usuario.id_usuario == id_usuario)
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')


def guardar_usuario(usuario: Usuario):
    """Inserta (usuario nuevo) o actualiza (usuario existente) con save()."""
    try:
        usuario.save()
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False


def guardar_usuario_con_perfil(usuario: Usuario, perfil):
    """Guarda Usuario + su perfil (Periodista o Lector) en una sola transacción.
    El perfil comparte PK con el usuario, por eso se fuerza el INSERT."""
    try:
        with database.atomic():
            usuario.save()
            perfil.usuario = usuario
            perfil.save(force_insert=True)
        return True
    except Exception as error:
        print(f'{mensaje_error_orm}{error}')
        return False
