from prettytable import PrettyTable

import negocio
from presentacion.entradas import (
    mostrar_tabla, mostrar_resultado, solicitar_texto, solicitar_numero,
    solicitar_url, confirmar)
from presentacion.presentacion_categorias import mostrar_categorias
from presentacion.presentacion_etiquetas import mostrar_etiquetas


def mostrar_noticias_publicadas():
    mostrar_tabla(negocio.lista_noticias_publicadas(PrettyTable()),
                  'Aún no hay noticias publicadas.')


def mostrar_mis_noticias():
    mostrar_tabla(negocio.lista_mis_noticias(PrettyTable()),
                  'Aún no ha redactado noticias.')


def buscar_noticias():
    titulo = solicitar_texto('Título (o parte) a buscar: ', 200)
    mostrar_tabla(negocio.buscar_noticias_titulo(PrettyTable(), titulo),
                  'No se encontraron noticias con ese título.')


def ver_detalle_noticia():
    id_noticia = solicitar_numero('Id de la noticia: ')
    detalle, mensaje = negocio.detalle_noticia(id_noticia)
    if detalle is None:
        print(f'\n{mensaje}\n')
        return
    print(f'\n=== {detalle["titulo"]} ===')
    print(f'Autor: {detalle["autor"]} | Estado: {detalle["estado"]} | '
          f'Visitas: {detalle["visitas"]}')
    print(f'Creada: {detalle["fecha_creacion"]} | '
          f'Publicada: {detalle["fecha_publicacion"] or "-"}')
    print(f'Categorías: {", ".join(detalle["categorias"]) or "-"}')
    print(f'Etiquetas: {", ".join(detalle["etiquetas"]) or "-"}')
    if detalle['resumen']:
        print(f'Resumen: {detalle["resumen"]}')
    print(f'\n{detalle["contenido"]}\n')
    if detalle['recursos']:
        print('Recursos adjuntos:')
        for recurso in detalle['recursos']:
            print(f'  - {recurso}')
    print('\nComentarios:')
    mostrar_tabla(negocio.lista_comentarios_noticia(PrettyTable(), id_noticia),
                  'Esta noticia aún no tiene comentarios.')


def agregar_noticia():
    print('\nNueva noticia (se crea como borrador)')
    titulo = solicitar_texto('Título: ', 200)
    resumen = solicitar_texto('Resumen (ENTER para omitir): ', 255, opcional=True)
    contenido = solicitar_texto('Contenido: ', 5000)
    mostrar_resultado(negocio.crear_noticia(titulo, contenido, resumen))


def modificar_noticia():
    mostrar_mis_noticias()
    id_noticia = solicitar_numero('Id de la noticia a editar: ')
    print('ENTER conserva el valor actual.')
    titulo = solicitar_texto('Título nuevo: ', 200, opcional=True)
    resumen = solicitar_texto('Resumen nuevo: ', 255, opcional=True)
    contenido = solicitar_texto('Contenido nuevo: ', 5000, opcional=True)
    mostrar_resultado(negocio.actualizar_noticia(id_noticia, titulo, contenido, resumen))


def cambiar_estado():
    mostrar_mis_noticias()
    id_noticia = solicitar_numero('Id de la noticia: ')
    siguientes = negocio.estados_siguientes(id_noticia)
    if siguientes is None:
        print('\nNoticia no encontrada o no le pertenece.\n')
        return
    if not siguientes:
        print('\nLa noticia no admite más cambios de estado.\n')
        return
    print('Estados disponibles:')
    for numero, estado in enumerate(siguientes, start=1):
        print(f'[{numero}] - {estado}')
    opcion = solicitar_numero('Seleccione el nuevo estado: ')
    if opcion > len(siguientes):
        print('\nOpción fuera de rango.\n')
        return
    mostrar_resultado(negocio.cambiar_estado_noticia(id_noticia, siguientes[opcion - 1]))


def agregar_categoria_a_noticia():
    mostrar_mis_noticias()
    id_noticia = solicitar_numero('Id de la noticia: ')
    mostrar_categorias()
    id_categoria = solicitar_numero('Id de la categoría a agregar: ')
    mostrar_resultado(negocio.agregar_categoria_a_noticia(id_noticia, id_categoria))


def agregar_etiqueta_a_noticia():
    mostrar_mis_noticias()
    id_noticia = solicitar_numero('Id de la noticia: ')
    mostrar_etiquetas()
    id_etiqueta = solicitar_numero('Id de la etiqueta a agregar: ')
    mostrar_resultado(negocio.agregar_etiqueta_a_noticia(id_noticia, id_etiqueta))


def adjuntar_recurso():
    mostrar_mis_noticias()
    id_noticia = solicitar_numero('Id de la noticia: ')
    url = solicitar_url('URL del recurso (http:// o https://): ')
    tipo = solicitar_texto('Tipo (Imagen, Video, Enlace...): ', 50)
    mostrar_resultado(negocio.adjuntar_recurso(id_noticia, url, tipo))


def quitar_noticia():
    mostrar_mis_noticias()
    id_noticia = solicitar_numero('Id de la noticia a eliminar: ')
    if confirmar('Esta acción es permanente. ¿Eliminar la noticia?'):
        mostrar_resultado(negocio.eliminar_noticia(id_noticia))
