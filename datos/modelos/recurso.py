from peewee import AutoField, CharField, ForeignKeyField

from datos.modelos.models import BaseModel
from datos.modelos.noticia import Noticia


class Recurso(BaseModel):
    id_recurso = AutoField()
    url = CharField(max_length=500)
    tipo = CharField(max_length=50)
    noticia = ForeignKeyField(
        Noticia, column_name='id_noticia',
        backref='recursos', on_delete='CASCADE')

    class Meta:
        table_name = 'recurso'
