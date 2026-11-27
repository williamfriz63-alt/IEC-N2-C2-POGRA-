from collections.abc import Callable

import negocio
from auxiliares import (
    menu_periodista, menu_lector, menu_noticias, menu_categorias,
    menu_etiquetas, menu_usuarios, menu_comentarios, opcion_volver,
    opcion_invalida)
from presentacion.presentacion_usuario import (
    mostrar_usuarios, agregar_periodista, agregar_lector, modificar_usuario,
    deshabilitar_usuario, habilitar_usuario, mostrar_perfil)
from presentacion.presentacion_noticias import (
    mostrar_noticias_publicadas, mostrar_mis_noticias, buscar_noticias,
    ver_detalle_noticia, agregar_noticia, modificar_noticia, cambiar_estado,
    agregar_categoria_a_noticia, agregar_etiqueta_a_noticia, adjuntar_recurso,
    quitar_noticia)
from presentacion.presentacion_categorias import (
    mostrar_categorias, buscar_categoria, agregar_categoria_nueva,
    modificar_categoria, quitar_categoria, mostrar_noticias_de_categoria)
from presentacion.presentacion_etiquetas import (
    mostrar_etiquetas, agregar_etiqueta_nueva, modificar_etiqueta,
    quitar_etiqueta, mostrar_noticias_de_etiqueta)
from presentacion.presentacion_comentarios import (
    comentar, mostrar_mis_comentarios, modificar_comentario, quitar_comentario)


def _ejecutar_menu(opciones: dict[str, str],
                   acciones: dict[str, Callable[[], None]],
                   mensaje_salida: str = opcion_volver) -> None:
    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion = input('Ingrese su opción: ').strip()
        if opcion not in opciones:
            print(opcion_invalida)
        elif opcion == '0':
            print(mensaje_salida)
            return
        else:
            acciones[opcion]()


def _menu_noticias() -> None:
    _ejecutar_menu(menu_noticias, {
        '1': mostrar_mis_noticias,
        '2': mostrar_noticias_publicadas,
        '3': buscar_noticias,
        '4': ver_detalle_noticia,
        '5': agregar_noticia,
        '6': modificar_noticia,
        '7': cambiar_estado,
        '8': agregar_categoria_a_noticia,
        '9': agregar_etiqueta_a_noticia,
        '10': adjuntar_recurso,
        '11': quitar_noticia,
    })


def _menu_categorias() -> None:
    _ejecutar_menu(menu_categorias, {
        '1': mostrar_categorias,
        '2': buscar_categoria,
        '3': agregar_categoria_nueva,
        '4': modificar_categoria,
        '5': quitar_categoria,
        '6': mostrar_noticias_de_categoria,
    })


def _menu_etiquetas() -> None:
    _ejecutar_menu(menu_etiquetas, {
        '1': mostrar_etiquetas,
        '2': agregar_etiqueta_nueva,
        '3': modificar_etiqueta,
        '4': quitar_etiqueta,
        '5': mostrar_noticias_de_etiqueta,
    })


def _menu_usuarios() -> None:
    _ejecutar_menu(menu_usuarios, {
        '1': mostrar_usuarios,
        '2': agregar_periodista,
        '3': agregar_lector,
        '4': modificar_usuario,
        '5': deshabilitar_usuario,
        '6': habilitar_usuario,
    })


def _menu_comentarios() -> None:
    _ejecutar_menu(menu_comentarios, {
        '1': mostrar_mis_comentarios,
        '2': modificar_comentario,
        '3': quitar_comentario,
    })


def _menu_periodista() -> None:
    _ejecutar_menu(menu_periodista, {
        '1': _menu_noticias,
        '2': _menu_categorias,
        '3': _menu_etiquetas,
        '4': _menu_usuarios,
        '5': mostrar_perfil,
    }, 'Cerrando sesión...\n')


def _menu_lector() -> None:
    _ejecutar_menu(menu_lector, {
        '1': mostrar_noticias_publicadas,
        '2': buscar_noticias,
        '3': ver_detalle_noticia,
        '4': comentar,
        '5': _menu_comentarios,
        '6': mostrar_perfil,
    }, 'Cerrando sesión...\n')


def menu_principal() -> None:
    """Menú según el rol del usuario autenticado. Al volver, cierra la sesión."""
    if not negocio.hay_sesion():
        return
    print(f'\nSesión: {negocio.nombre_usuario_actual()} ({negocio.rol_actual()})')
    if negocio.es_periodista():
        _menu_periodista()
    else:
        _menu_lector()
    negocio.cerrar_sesion()
