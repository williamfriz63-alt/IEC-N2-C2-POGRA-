from prettytable import PrettyTable

import negocio
from presentacion.entradas import (
    mostrar_tabla, mostrar_resultado, solicitar_texto, solicitar_numero, confirmar)


def mostrar_categorias():
    mostrar_tabla(negocio.lista_categorias(PrettyTable()))


def buscar_categoria():
    nombre = solicitar_texto('Nombre (o parte) de la categoría: ', 100)
    tabla, encontradas = negocio.buscar_categorias_nombre(PrettyTable(), nombre)
    mostrar_tabla(tabla, 'No se encontraron categorías.')


def agregar_categoria_nueva():
    nombre = solicitar_texto('Nombre de la categoría: ', 100)
    descripcion = solicitar_texto('Descripción (ENTER para omitir): ', 500, opcional=True)
    mostrar_resultado(negocio.crear_categoria(nombre, descripcion))


def modificar_categoria():
    mostrar_categorias()
    id_categoria = solicitar_numero('Id de la categoría a modificar: ')
    if negocio.existe_categoria(id_categoria) is None:
        print('Categoría no encontrada.\n')
        return
    print('ENTER conserva el valor actual.')
    nombre = solicitar_texto('Nombre nuevo: ', 100, opcional=True)
    descripcion = solicitar_texto('Descripción nueva: ', 500, opcional=True)
    mostrar_resultado(negocio.actualizar_categoria(id_categoria, nombre, descripcion))


def quitar_categoria():
    mostrar_categorias()
    id_categoria = solicitar_numero('Id de la categoría a eliminar: ')
    nombre = negocio.existe_categoria(id_categoria)
    if nombre is None:
        print('Categoría no encontrada.\n')
        return
    if confirmar(f'¿Eliminar la categoría "{nombre}"?'):
        mostrar_resultado(negocio.eliminar_categoria(id_categoria))


def mostrar_noticias_de_categoria():
    mostrar_categorias()
    id_categoria = solicitar_numero('Id de la categoría: ')
    if negocio.existe_categoria(id_categoria) is None:
        print('Categoría no encontrada.\n')
        return
    mostrar_tabla(negocio.lista_noticias_categoria(PrettyTable(), id_categoria),
                  'No hay noticias publicadas en esta categoría.')
