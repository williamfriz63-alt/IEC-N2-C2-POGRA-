import bcrypt


def hashear_contrasena(contrasena: str) -> str:
    """Genera el hash bcrypt (con sal incluida) que se guarda en la BD."""
    hash_bytes = bcrypt.hashpw(contrasena.encode('utf-8'), bcrypt.gensalt())
    return hash_bytes.decode('utf-8')


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Compara una contraseña ingresada contra el hash almacenado."""
    try:
        return bcrypt.checkpw(contrasena.encode('utf-8'),
                              hash_guardado.encode('utf-8'))
    except (ValueError, TypeError, AttributeError):
        # hash corrupto o contraseña guardada en texto plano: nunca autentica
        return False
