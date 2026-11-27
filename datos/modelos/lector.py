from datetime import date

from peewee import DateField, ForeignKeyField

from datos.modelos.models import BaseModel
from datos.modelos.usuario import Usuario


class Lector(BaseModel):
    usuario = ForeignKeyField(
        Usuario, column_name='id_usuario', primary_key=True,
        backref='lector_perfil', on_delete='CASCADE')
    fecha_registro = DateField(default=date.today)

    class Meta:
        table_name = 'lector'
