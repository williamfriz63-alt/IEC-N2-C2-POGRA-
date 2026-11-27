from prettytable import PrettyTable

import negocio
from presentacion.entradas import (
    mostrar_tabla, mostrar_resultado, solicitar_texto, solicitar_correo,
    solicitar_rut, solicitar_contrasena_nueva, solicitar_clave_login, confirmar)


def mostrar_usuarios():
    mostrar_tabla(negocio.lista_usuarios(PrettyTable()))


def registrar_lector_publico():
    """Auto-registro de lectores desde la pantalla de acceso."""
    print('\nRegistro de Lector')
    print('==================')
    nombre = solicitar_texto('Nombre completo: ', 100)
    correo = solicitar_correo('Correo: ')
    contrasena = solicitar_contrasena_nueva()
    mostrar_resultado(negocio.registrar_lector(nombre, correo, contrasena))


def agregar_periodista():
    print('\nRegistro de Periodista')
    print('======================')
    nombre = solicitar_texto('Nombre completo: ', 100)
    correo = solicitar_correo('Correo: ')
    especialidad = solicitar_texto('Especialidad (ENTER para omitir): ', 100, opcional=True)
    rut = solicitar_rut('RUT (12.345.678-9): ')
    contrasena = solicitar_contrasena_nueva()
    mostrar_resultado(negocio.registrar_periodista(
        nombre, correo, contrasena, especialidad, rut))


def agregar_lector():
    registrar_lector_publico()


def modificar_usuario():
    print('\nModificar usuario')
    print('=================')
    mostrar_usuarios()
    correo = solicitar_correo('Correo del usuario a modificar: ')
    datos = negocio.datos_usuario_correo(correo)
    if datos is None:
        print('Usuario no encontrado.\n')
        return
    print(f'Editando a {datos["nombre"]} ({datos["rol"]}). ENTER conserva el valor actual.')
    nombre = solicitar_texto('Nombre: ', 100, opcional=True)
    correo_nuevo = solicitar_correo('Correo nuevo: ', opcional=True)
    especialidad = rut = ''
    if datos['rol'] == 'periodista':
        especialidad = solicitar_texto('Especialidad: ', 100, opcional=True)
        rut = solicitar_rut('RUT: ', opcional=True)
    mostrar_resultado(negocio.actualizar_usuario(
        correo, nombre, correo_nuevo, especialidad, rut))


def deshabilitar_usuario():
    print('\nDeshabilitar usuario')
    print('====================')
    correo = solicitar_correo('Correo del usuario: ')
    datos = negocio.datos_usuario_correo(correo)
    if datos is None:
        print('Usuario no encontrado.\n')
        return
    print(f'Usuario: {datos["nombre"]} | Rol: {datos["rol"]}')
    if confirmar('¿Está seguro de deshabilitar a este usuario?'):
        mostrar_resultado(negocio.deshabilitar_usuario(correo))


def habilitar_usuario():
    print('\nHabilitar usuario')
    print('=================')
    correo = solicitar_correo('Correo del usuario: ')
    mostrar_resultado(negocio.habilitar_usuario(correo))


def mostrar_perfil():
    perfil = negocio.obtener_perfil()
    if perfil is None:
        print('No hay una sesión activa.')
        return
    print('\nMi perfil')
    print('=========')
    for clave, valor in perfil.items():
        print(f'{clave}: {valor or "-"}')
    print()
    if confirmar('¿Desea cambiar su contraseña?'):
        actual = solicitar_clave_login('Contraseña actual: ')
        nueva = solicitar_contrasena_nueva('Contraseña nueva: ')
        mostrar_resultado(negocio.cambiar_contrasena(actual, nueva))
