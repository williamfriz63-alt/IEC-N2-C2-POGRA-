import negocio
from auxiliares import (
    nombre_app, version_app, menu_acceso, opcion_invalida, mensaje_salida,
    max_intentos_login)
from presentacion.entradas import solicitar_correo, solicitar_clave_login
from presentacion.presentacion_usuario import registrar_lector_publico


def _solicitar_credenciales():
    for intento in range(1, max_intentos_login + 1):
        email = solicitar_correo('Correo: ')
        contrasena = solicitar_clave_login('Contraseña: ')
        ok, mensaje = negocio.iniciar_sesion(email, contrasena)
        print(f'\n{mensaje}\n')
        if ok:
            return True
        restantes = max_intentos_login - intento
        if restantes:
            print(f'Le quedan {restantes} intento(s).\n')
    print('Demasiados intentos fallidos.\n')
    return False


def login():
    """Pantalla de acceso obligatoria. Retorna True si el usuario inició
    sesión y False si decidió salir. Sin sesión no se muestra ningún menú."""
    titulo = f'{nombre_app} v{version_app}'
    print(f'\n{titulo}\n{"=" * len(titulo)}')

    while True:
        for clave, valor in menu_acceso.items():
            print(f'[{clave}] - {valor}')
        opcion = input('Ingrese su opción: ').strip()

        if opcion == '1':
            if _solicitar_credenciales():
                return True
        elif opcion == '2':
            registrar_lector_publico()
        elif opcion == '0':
            print(mensaje_salida)
            return False
        else:
            print(opcion_invalida)
