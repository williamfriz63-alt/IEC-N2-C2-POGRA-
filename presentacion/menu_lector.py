def solicitar_datos_lector():
    print("\n--- Registro de Nuevo Lector ---")
    nombre = input("Ingrese el nombre completo del lector: ")
    email = input("Ingrese el correo electrónico: ")
    contrasena = input("Ingrese la contraseña: ")
    rut = input("Ingrese el RUT: ")
    
    print(f"\n[Éxito] Datos recopilados para el lector: {nombre}")
    
    return {
        "nombre": nombre,
        "email": email,
        "contrasena": contrasena,
        "rut": rut
    }