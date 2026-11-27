import maskpass

from auxiliares import (
    validar_largo_string, validar_correo, validar_rut, validar_numero,
    validar_contrasena, validar_url, validar_confirmacion)


def mostrar_tabla(tabla, vacio='No hay registros para mostrar.'):
    if len(tabla.rows) == 0:
        print(vacio)
    else:
        print(tabla)


def solicitar_texto(prompt, maximo, opcional=False):
    """Texto obligatorio, o vacío ('') si es opcional y el usuario presiona ENTER."""
    while True:
        valor = input(prompt).strip()
        if opcional and valor == '':
            return ''
        valor, mensaje = validar_largo_string(valor, maximo)
        if valor != '':
            return valor
        print(mensaje)


def solicitar_numero(prompt, opcional=False):
    while True:
        valor = input(prompt).strip()
        if opcional and valor == '':
            return ''
        numero, mensaje = validar_numero(valor)
        if numero > 0:
            return numero
        print(mensaje)


def solicitar_correo(prompt, opcional=False):
    while True:
        valor = input(prompt).strip()
        if opcional and valor == '':
            return ''
        correo, mensaje = validar_correo(valor)
        if correo != '':
            return correo
        print(mensaje)


def solicitar_rut(prompt, opcional=False):
    while True:
        valor = input(prompt).strip()
        if opcional and valor == '':
            return ''
        rut, mensaje = validar_rut(valor)
        if rut != '':
            return rut
        print(mensaje)


def solicitar_url(prompt):
    while True:
        url, mensaje = validar_url(input(prompt).strip())
        if url != '':
            return url
        print(mensaje)


def solicitar_clave_login(prompt='Contraseña: '):
    """Contraseña oculta con * (maskpass). No valida complejidad: solo se compara."""
    return maskpass.askpass(prompt=prompt, mask='*')


def solicitar_contrasena_nueva(prompt='Contraseña: '):
    """Pide una contraseña nueva oculta, valida su complejidad y exige confirmarla."""
    while True:
        print('Contraseña segura:')
        print('- Entre 8 y 15 caracteres\n- Al menos una mayúscula y una minúscula')
        print('- Al menos un dígito\n- Al menos un símbolo: !@#$%&/')
        contrasena = maskpass.askpass(prompt=prompt, mask='*')
        contrasena, errores = validar_contrasena(contrasena)
        if errores:
            print('Contraseña inválida, resuelva lo siguiente:')
            for error in errores:
                print('-', error)
            continue
        repetida = maskpass.askpass(prompt='Repita la contraseña: ', mask='*')
        if repetida != contrasena:
            print('Las contraseñas no coinciden, intente nuevamente.\n')
            continue
        return contrasena


def confirmar(prompt):
    while True:
        respuesta = validar_confirmacion(input(f'{prompt} (s/n): '))
        if respuesta is not None:
            return respuesta
        print('Responda "s" o "n".')


def mostrar_resultado(resultado):
    """Muestra el (ok, mensaje) que entrega la capa de negocio."""
    _, mensaje = resultado
    print(f'\n{mensaje}\n')
