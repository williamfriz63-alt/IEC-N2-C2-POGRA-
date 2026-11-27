from prettytable import PrettyTable

import negocio
from presentacion.entradas import (
    mostrar_tabla, mostrar_resultado, solicitar_texto, solicitar_numero, confirmar)
from presentacion.presentacion_noticias import mostrar_noticias_publicadas


def comentar():
    mostrar_noticias_publicadas()
    id_noticia = solicitar_numero('Id de la noticia a comentar: ')
    texto = solicitar_texto('Su comentario: ', 1000)
    mostrar_resultado(negocio.comentar_noticia(id_noticia, texto))


def mostrar_mis_comentarios():
    mostrar_tabla(negocio.lista_mis_comentarios(PrettyTable()),
                  'Aún no ha realizado comentarios.')


def modificar_comentario():
    mostrar_mis_comentarios()
    id_comentario = solicitar_numero('Id del comentario a editar: ')
    texto = solicitar_texto('Nuevo texto: ', 1000)
    mostrar_resultado(negocio.editar_comentario(id_comentario, texto))


def quitar_comentario():
    mostrar_mis_comentarios()
    id_comentario = solicitar_numero('Id del comentario a eliminar: ')
    if confirmar('¿Eliminar el comentario?'):
        mostrar_resultado(negocio.eliminar_comentario(id_comentario))
