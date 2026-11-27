from presentacion import login, menu_principal


def main():
    try:
        # Login obligatorio: sin sesión no se accede al menú.
        # Al cerrar sesión se vuelve a pedir el login.
        while login():
            menu_principal()
    except (KeyboardInterrupt, EOFError):
        print('\nSaliendo del sistema...')


if __name__ == '__main__':
    main()
