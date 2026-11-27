from datetime import date

from peewee import AutoField, TextField, DateField, ForeignKeyField

from datos.modelos.models import BaseModel
from datos.modelos.lector import Lector
from datos.modelos.noticia import Noticia


class Comentario(BaseModel):
    id_comentario = AutoField()
    contenido = TextField()
    fecha = DateField(default=date.today)
    lector = ForeignKeyField(
        Lector, column_name='id_lector',
        backref='comentarios', on_delete='CASCADE')
    noticia = ForeignKeyField(
        Noticia, column_name='id_noticia',
        backref='comentarios', on_delete='CASCADE')

    class Meta:
        table_name = 'comentario'
