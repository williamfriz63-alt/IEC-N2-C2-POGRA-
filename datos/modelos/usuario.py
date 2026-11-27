from peewee import AutoField, CharField, BooleanField

from datos.modelos.models import BaseModel


class Usuario(BaseModel):
    id_usuario = AutoField()
    nombre = CharField(max_length=100)
    email = CharField(max_length=150, unique=True)
    contrasena = CharField(max_length=255)  # hash bcrypt, nunca texto plano
    habilitado = BooleanField(default=True)

    class Meta:
        table_name = 'usuario'