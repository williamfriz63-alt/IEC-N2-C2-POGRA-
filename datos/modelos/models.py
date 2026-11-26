from peewee import (
    Model, CharField, DateField, AutoField, IntegerField,
    TextField, ForeignKeyField, CompositeKey
)
from datos.conexion import base_datos

database = base_datos()


class BaseModel(Model):
    class Meta:
        database = database


# ----------------------------------------------------------------------
# 1. USUARIOS Y SUS ROLES
# ----------------------------------------------------------------------

class Usuario(BaseModel):
    id_usuario = AutoField()
    nombre = CharField(max_length=100)
    email = CharField(max_length=150, unique=True)
    contrasena = CharField(max_length=255)

    class Meta:
        table_name = 'Usuario'


class Periodista(BaseModel):
    usuario = ForeignKeyField(
        Usuario, column_name='id_usuario', primary_key=True,
        backref='periodista_perfil', on_delete='CASCADE'
    )
    especialidad = CharField(max_length=100, null=True)
    rut = CharField(max_length=20, unique=True)

    class Meta:
        table_name = 'Periodista'


class Lector(BaseModel):
    usuario = ForeignKeyField(
        Usuario, column_name='id_usuario', primary_key=True,
        backref='lector_perfil', on_delete='CASCADE'
    )
    fecha_registro = DateField()

    class Meta:
        table_name = 'Lector'


# ----------------------------------------------------------------------
# 2. CATEGORÍAS Y ETIQUETAS
# ----------------------------------------------------------------------

class Categoria(BaseModel):
    id_categoria = AutoField()
    nombre = CharField(max_length=100)
    descripcion = TextField(null=True)

    class Meta:
        table_name = 'Categoria'


class Etiqueta(BaseModel):
    id_etiqueta = AutoField()
    nombre = CharField(max_length=50)

    class Meta:
        table_name = 'Etiqueta'


# ----------------------------------------------------------------------
# 3. NOTICIA Y RECURSOS
# ----------------------------------------------------------------------

class Noticia(BaseModel):
    id_noticia = AutoField()
    titulo = CharField(max_length=200)
    contenido = TextField()
    resumen = CharField(max_length=255, null=True)
    fecha_creacion = DateField()
    fecha_publicacion = DateField(null=True)
    estado = CharField(max_length=30, default='Borrador')
    visitas = IntegerField(default=0)
    periodista = ForeignKeyField(
        Periodista, column_name='id_periodista',
        backref='noticias_redactadas', on_delete='CASCADE'
    )

    class Meta:
        table_name = 'Noticia'


class Recurso(BaseModel):
    id_recurso = AutoField()
    url = CharField(max_length=500)
    tipo = CharField(max_length=50)
    noticia = ForeignKeyField(
        Noticia, column_name='id_noticia',
        backref='recursos', on_delete='CASCADE'
    )

    class Meta:
        table_name = 'Recurso'


# ----------------------------------------------------------------------
# 4. COMENTARIOS
# ----------------------------------------------------------------------

class Comentario(BaseModel):
    id_comentario = AutoField()
    contenido = TextField()
    fecha = DateField()
    lector = ForeignKeyField(
        Lector, column_name='id_lector',
        backref='comentarios', on_delete='CASCADE'
    )
    noticia = ForeignKeyField(
        Noticia, column_name='id_noticia',
        backref='comentarios', on_delete='CASCADE'
    )

    class Meta:
        table_name = 'Comentario'


# ----------------------------------------------------------------------
# 5. TABLAS INTERMEDIAS (N:M)
# ----------------------------------------------------------------------

class NoticiaCategoria(BaseModel):
    noticia = ForeignKeyField(
        Noticia, column_name='id_noticia', on_delete='CASCADE'
    )
    categoria = ForeignKeyField(
        Categoria, column_name='id_categoria', on_delete='CASCADE'
    )

    class Meta:
        table_name = 'Noticia_Categoria'
        primary_key = CompositeKey('noticia', 'categoria')


class NoticiaEtiqueta(BaseModel):
    noticia = ForeignKeyField(
        Noticia, column_name='id_noticia', on_delete='CASCADE'
    )
    etiqueta = ForeignKeyField(
        Etiqueta, column_name='id_etiqueta', on_delete='CASCADE'
    )

    class Meta:
        table_name = 'Noticia_Etiqueta'
        primary_key = CompositeKey('noticia', 'etiqueta')