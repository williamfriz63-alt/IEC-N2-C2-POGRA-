from decouple import config
from peewee import MySQLDatabase


def base_datos():
    """Crea la conexión MySQL usando los datos del archivo .env"""
    conexion = MySQLDatabase(config('db'), **{
        'charset': 'utf8mb4',
        'host': config('host'),
        'port': config('port', cast=int),
        'user': config('user'),
        'password': config('password')})
    return conexion
