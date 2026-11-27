from auxiliares.info_app import credenciales_invalidas, rol_periodista, rol_lector
from datos.repositorio.repo_usuarios import obtener_usuario_correo
from datos.repositorio.repo_periodistas import obtener_periodista_id
from negocio.negocio_seguridad import verificar_contrasena

# Estado de la sesión activa (vive solo mientras corre la aplicación)
_sesion = {'id': None, 'nombre': None, 'email': None, 'rol': None}


def hay_sesion():
    return _sesion['id'] is not None


def id_usuario_actual():
    return _sesion['id']


def nombre_usuario_actual():
    return _sesion['nombre']


def rol_actual():
    return _sesion['rol']


def es_periodista():
    return _sesion['rol'] == rol_periodista


def es_lector():
    return _sesion['rol'] == rol_lector


def iniciar_sesion(email, contrasena):
    """Valida credenciales. Retorna (ok, mensaje). Mensaje genérico para no
    revelar si falló el correo o la contraseña."""
    usuario = obtener_usuario_correo(email)
    if usuario is None or not verificar_contrasena(contrasena, usuario.contrasena):
        return False, credenciales_invalidas
    if not usuario.habilitado:
        return False, 'Su usuario se encuentra deshabilitado. Contacte a un periodista.'

    rol = rol_periodista if obtener_periodista_id(usuario.id_usuario) else rol_lector
    _sesion.update({'id': usuario.id_usuario, 'nombre': usuario.nombre,
                    'email': usuario.email, 'rol': rol})
    return True, f'Bienvenido/a {usuario.nombre} ({rol}).'


def cerrar_sesion():
    _sesion.update({'id': None, 'nombre': None, 'email': None, 'rol': None})
    return True


def obtener_perfil():
    """Perfil del usuario con sesión activa (Usuario.obtener_perfil del UML)."""
    if not hay_sesion():
        return None
    perfil = {'Nombre': _sesion['nombre'], 'Correo': _sesion['email'],
              'Rol': _sesion['rol']}
    if es_periodista():
        periodista = obtener_periodista_id(_sesion['id'])
        if periodista:
            perfil['Especialidad'] = periodista.especialidad
            perfil['RUT'] = periodista.rut
    return perfil
