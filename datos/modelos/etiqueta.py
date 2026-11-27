from peewee import AutoField, CharField

from datos.modelos.models import BaseModel


class Etiqueta(BaseModel):
    id_etiqueta = AutoField()
    nombre = CharField(max_length=50)

    class Meta:
        table_name = 'etiqueta'
