import re
from datetime import datetime


def validar_rut(rut):
    """Valida formato y dígito verificador de RUT (ej. Periodista.rut)."""
    patron_rut = r'^\d{1,3}(?:\.\d{3})*-?[0-9kK]$'

    if re.match(patron_rut, rut):
        rut_limpio = rut.replace('.', '').replace('-', '')
        digito_verificador = rut_limpio[-1]
        numero_rut = rut_limpio[:-1]
        rut_invertido = numero_rut[::-1]

        multiplicador = 2
        suma = []

        for num in rut_invertido:
            multiplicacion = int(num) * multiplicador
            suma.append(multiplicacion)
            multiplicador += 1
            if multiplicador > 7:
                multiplicador = 2

        resto = sum(suma) % 11
        dig_ver_calc = 11 - resto

        if dig_ver_calc == 11:
            dig_ver_calc = '0'
        elif dig_ver_calc == 10:
            dig_ver_calc = 'K'
        else:
            dig_ver_calc = str(dig_ver_calc)

        if digito_verificador.lower() == dig_ver_calc.lower():
            mensaje = 'RUT válido'
            return rut, mensaje
        else:
            rut = ''
            mensaje = 'RUT inválido, ingrese nuevamente...\n'
    else:
        mensaje = 'Formato de RUT NO corresponde, ingrese nuevamente...\n'
        rut = ''
    return rut, mensaje


def validar_largo_string(valor, largo, min_largo=1):
    """Valida texto no vacío y dentro de un máximo de caracteres."""
    texto = valor.strip() if isinstance(valor, str) else ''
    if len(texto) < min_largo:
        mensaje = f'El dato debe tener al menos {min_largo} caracteres, ingrese nuevamente...\n'
        return '', mensaje
    if len(texto) > largo:
        mensaje = f'Su dato supera los {largo} caracteres permitidos, ingrese nuevamente...\n'
        return '', mensaje
    return texto, 'Dato correcto\n'


def validar_correo(correo):
    """Valida formato de correo electrónico (Usuario.Email)."""
    patron_correo = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(patron_correo, correo):
        mensaje = 'Formato de correo válido.'
    else:
        mensaje = 'Formato de correo NO corresponde, ingrese nuevamente...'
        correo = ''
    return correo, mensaje


def validar_numero(valor, permitir_cero=False):
    """Valida números enteros (IDs, etc.)."""
    try:
        numero = int(valor)
        if not permitir_cero and numero <= 0:
            return 0, 'El número debe ser mayor que cero, ingrese nuevamente...'
        return numero, 'Número Válido'
    except (ValueError, TypeError):
        return 0, 'Valor NO corresponde a un número, ingrese nuevamente...'


def validar_fecha(fecha_str):
    """Valida fechas en formato DD/MM/AAAA (fecha_registro, fecha_creacion, etc.)."""
    patron_fecha = r'^\b(0[1-9]|[12]\d|3[01])[/](0[1-9]|1[0-2])[/](19\d\d|20\d\d)\b$'
    if re.match(patron_fecha, fecha_str):
        try:
            fecha_dt = datetime.strptime(fecha_str, '%d/%m/%Y').date()
            mensaje = 'Formato de fecha correcto'
            return fecha_dt, mensaje
        except ValueError:
            mensaje = 'Fecha Inválida, ingrese nuevamente...\n'
            return '', mensaje
    else:
        mensaje = 'Fecha Inválida, ingrese nuevamente...\n'
        return '', mensaje


def validar_contrasena(contrasena):
    """Valida complejidad de contraseña (Usuario.contrasena)."""
    errores = []

    if len(contrasena) < 8 or len(contrasena) > 15:
        errores.append("La contraseña debe tener entre 8 y 15 caracteres.")

    if not any(c.isupper() for c in contrasena):
        errores.append("La contraseña debe contener al menos una letra mayúscula.")

    if not any(c.islower() for c in contrasena):
        errores.append("La contraseña debe contener al menos una letra minúscula.")

    if not any(c.isdigit() for c in contrasena):
        errores.append("La contraseña debe contener al menos un número.")

    if not any(c in "!@#$%&/" for c in contrasena):
        errores.append(
            "La contraseña debe contener al menos uno de los siguientes caracteres especiales: !, @, #, $, %, &, /."
        )

    if len(errores) > 0:
        contrasena = ''

    return contrasena, errores


def validar_estado_noticia(estado):
    """Valida estados permitidos para Noticia.estado."""
    estados_validos = {
        '1': 'borrador',
        '2': 'en_revision',
        '3': 'publicada',
        '4': 'archivada',
        'borrador': 'borrador',
        'en_revision': 'en_revision',
        'publicada': 'publicada',
        'archivada': 'archivada',
    }
    clave = estado.strip().lower() if isinstance(estado, str) else ''
    if clave in estados_validos:
        return estados_validos[clave], 'Estado de noticia válido'
    return '', 'Estado de noticia inválido (borrador, en_revision, publicada, archivada)'


def validar_url(url):
    """Valida formato básico de URL (Recurso.url)."""
    patron_url = r'^https?://[^\s/$.?#].[^\s]*$'
    if isinstance(url, str) and re.match(patron_url, url.strip()):
        return url.strip(), 'URL válida'
    return '', 'URL inválida, debe comenzar con http:// o https://'

def validar_confirmacion(valor):
    """Valida respuestas Si/No. Retorna True, False o None si no corresponde."""
    respuesta = valor.strip().lower() if isinstance(valor, str) else ''
    if respuesta in ('s', 'si', 'sí'):
        return True
    if respuesta in ('n', 'no'):
        return False
    return None