nombre_app = 'Plataforma de Noticias'
version_app = '3.0.0'

opcion_volver = 'Volviendo al menú anterior.\n'
opcion_invalida = 'Opción seleccionada NO corresponde...\nIntente nuevamente...\n'
mensaje_salida = 'Saliendo del sistema...\n'

mensaje_error = '❌ Ha ocurrido un error: '
mensaje_error_orm = '❌ [Error en Base de Datos]: '

# Seguridad / login
max_intentos_login = 3
credenciales_invalidas = 'Correo o contraseña incorrectos.'

# Roles del sistema
rol_periodista = 'periodista'
rol_lector = 'lector'

# Estados posibles de una noticia y transiciones permitidas
estado_borrador = 'borrador'
estado_revision = 'en_revision'
estado_publicada = 'publicada'
estado_archivada = 'archivada'

transiciones_estado = {
    estado_borrador: [estado_revision],
    estado_revision: [estado_publicada, estado_borrador],
    estado_publicada: [estado_archivada],
    estado_archivada: [estado_borrador],
}
