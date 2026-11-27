from PrettyTable import PrettyTable

from auxiliares.info_app import mensaje_error, rol_periodista, rol_lector
from datos.modelos.usuario import Usuario
from datos.modelos.periodista import Periodista
from datos.modelos.lector import Lector
from datos.repositorio.repo_usuarios import (
    listado_usuarios, obtener_usuario_correo, obtener_usuario_id, guardar_usuario,
    guardar_usuario_con_perfil)
from datos.repositorio.repo_periodistas import (
    obtener_periodista_id, obtener_periodista_rut, guardar_periodista)
from negocio.negocio_seguridad import hashear_contrasena, verificar_contrasena
from negocio.negocio_sesion import id_usuario_actual


def _rol_de(id_usuario):
    return rol_periodista if obtener_periodista_id(id_usuario) else rol_lector


def lista_usuarios(tabla: PrettyTable):
    try:
        tabla.field_names = ['Id', 'Nombre', 'Correo', 'Rol', 'Estado']
        usuarios = listado_usuarios()
        if usuarios is not None:
            for usuario in usuarios:
                tabla.add_row([usuario.id_usuario, usuario.nombre, usuario.email,
                               _rol_de(usuario.id_usuario),
                               'Habilitado' if usuario.habilitado else 'Deshabilitado'])
    except Exception as error:
        print(f'{mensaje_error}{error}')
    return tabla


def registrar_lector(nombre, email, contrasena):
    if obtener_usuario_correo(email):
        return False, 'Ya existe un usuario registrado con ese correo.'
    usuario = Usuario(nombre=nombre, email=email,
                      contrasena=hashear_contrasena(contrasena), habilitado=True)
    if guardar_usuario_con_perfil(usuario, Lector()):
        return True, f'Lector "{nombre}" registrado con éxito.'
    return False, 'No fue posible registrar al lector.'


def registrar_periodista(nombre, email, contrasena, especialidad, rut):
    if obtener_usuario_correo(email):
        return False, 'Ya existe un usuario registrado con ese correo.'
    if obtener_periodista_rut(rut):
        return False, 'Ya existe un periodista registrado con ese RUT.'
    usuario = Usuario(nombre=nombre, email=email,
                      contrasena=hashear_contrasena(contrasena), habilitado=True)
    perfil = Periodista(especialidad=especialidad or None, rut=rut)
    if guardar_usuario_con_perfil(usuario, perfil):
        return True, f'Periodista "{nombre}" registrado con éxito.'
    return False, 'No fue posible registrar al periodista.'


def actualizar_usuario(email_objetivo, nombre, email_nuevo, especialidad, rut):
    """Los campos vacíos ('') conservan el valor actual."""
    usuario = obtener_usuario_correo(email_objetivo)
    if usuario is None:
        return False, 'Usuario no encontrado.'

    if email_nuevo and email_nuevo != usuario.email:
        if obtener_usuario_correo(email_nuevo):
            return False, 'Ya existe otro usuario con ese correo.'
        usuario.email = email_nuevo
    if nombre:
        usuario.nombre = nombre
    if not guardar_usuario(usuario):
        return False, 'No fue posible actualizar al usuario.'

    periodista = obtener_periodista_id(usuario.id_usuario)
    if periodista and (especialidad or rut):
        if rut and rut != periodista.rut:
            otro = obtener_periodista_rut(rut)
            if otro:
                return False, 'Ya existe otro periodista con ese RUT.'
            periodista.rut = rut
        if especialidad:
            periodista.especialidad = especialidad
        if not guardar_periodista(periodista):
            return False, 'No fue posible actualizar los datos de periodista.'
    return True, 'Usuario actualizado con éxito.'


def _cambiar_habilitado(email, habilitado):
    usuario = obtener_usuario_correo(email)
    if usuario is None:
        return False, 'Usuario no encontrado.', None
    if not habilitado and usuario.id_usuario == id_usuario_actual():
        return False, 'No puede deshabilitar su propio usuario.', None
    if usuario.habilitado == habilitado:
        estado = 'habilitado' if habilitado else 'deshabilitado'
        return False, f'El usuario ya se encuentra {estado}.', None
    usuario.habilitado = habilitado
    if guardar_usuario(usuario):
        accion = 'habilitado' if habilitado else 'deshabilitado'
        return True, f'Usuario {usuario.nombre} {accion} con éxito.', usuario
    return False, 'No fue posible actualizar el usuario.', None


def deshabilitar_usuario(email):
    ok, mensaje, _ = _cambiar_habilitado(email, False)
    return ok, mensaje


def habilitar_usuario(email):
    ok, mensaje, _ = _cambiar_habilitado(email, True)
    return ok, mensaje


def datos_usuario_correo(email):
    """Datos básicos para mostrar antes de confirmar una acción (sin objetos ORM)."""
    usuario = obtener_usuario_correo(email)
    if usuario is None:
        return None
    return {'id': usuario.id_usuario, 'nombre': usuario.nombre,
            'email': usuario.email, 'rol': _rol_de(usuario.id_usuario),
            'habilitado': usuario.habilitado}


def cambiar_contrasena(contrasena_actual, contrasena_nueva):
    usuario = obtener_usuario_id(id_usuario_actual())
    if usuario is None:
        return False, 'No hay una sesión activa.'
    if not verificar_contrasena(contrasena_actual, usuario.contrasena):
        return False, 'La contraseña actual es incorrecta.'
    usuario.contrasena = hashear_contrasena(contrasena_nueva)
    if guardar_usuario(usuario):
        return True, 'Contraseña actualizada con éxito.'
    return False, 'No fue posible actualizar la contraseña.'
