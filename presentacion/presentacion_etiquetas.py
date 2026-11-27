from prettytable import PrettyTable

import negocio
from presentacion.entradas import (
    mostrar_tabla, mostrar_resultado, solicitar_texto, solicitar_numero, confirmar)


def mostrar_etiquetas():
    mostrar_tabla(negocio.lista_etiquetas(PrettyTable()))


def agregar_etiqueta_nueva():
    nombre = solicitar_texto('Nombre de la etiqueta: ', 50)
    mostrar_resultado(negocio.crear_etiqueta(nombre))


def modificar_etiqueta():
    mostrar_etiquetas()
    id_etiqueta = solicitar_numero('Id de la etiqueta a modificar: ')
    if negocio.existe_etiqueta(id_etiqueta) is None:
        print('Etiqueta no encontrada.\n')
        return
    nombre = solicitar_texto('Nombre nuevo (ENTER para conservar): ', 50, opcional=True)
    mostrar_resultado(negocio.actualizar_etiqueta(id_etiqueta, nombre))


def quitar_etiqueta():
    mostrar_etiquetas()
    id_etiqueta = solicitar_numero('Id de la etiqueta a eliminar: ')
    nombre = negocio.existe_etiqueta(id_etiqueta)
    if nombre is None:
        print('Etiqueta no encontrada.\n')
        return
    if confirmar(f'¿Eliminar la etiqueta "{nombre}"?'):
        mostrar_resultado(negocio.eliminar_etiqueta(id_etiqueta))


def mostrar_noticias_de_etiqueta():
    mostrar_etiquetas()
    id_etiqueta = solicitar_numero('Id de la etiqueta: ')
    if negocio.existe_etiqueta(id_etiqueta) is None:
        print('Etiqueta no encontrada.\n')
        return
    mostrar_tabla(negocio.lista_noticias_etiqueta(PrettyTable(), id_etiqueta),
                  'No hay noticias publicadas con esta etiqueta.')
