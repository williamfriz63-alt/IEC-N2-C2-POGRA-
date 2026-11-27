from datetime import date

from peewee import (
    AutoField, CharField, TextField, DateField, IntegerField, ForeignKeyField)

from datos.modelos.models import BaseModel
from datos.modelos.periodista import Periodista


class Noticia(BaseModel):
    id_noticia = AutoField()
    titulo = CharField(max_length=200)
    contenido = TextField()
    resumen = CharField(max_length=255, null=True)
    fecha_creacion = DateField(default=date.today)
    fecha_publicacion = DateField(null=True)
    estado = CharField(max_length=30, default='borrador')
    visitas = IntegerField(default=0)
    periodista = ForeignKeyField(
        Periodista, column_name='id_periodista',
        backref='noticias', on_delete='CASCADE')

    class Meta:
        table_name = 'noticia'
