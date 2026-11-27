-- Creación de la base de datos y todas las tablas (versión base)
CREATE DATABASE IF NOT EXISTS plataforma_de_noticias
    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE plataforma_de_noticias;

-- 1. Tabla base: usuario (la contraseña se guarda como hash bcrypt, ~60 caracteres)
CREATE TABLE usuario (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    contrasena VARCHAR(255) NOT NULL
);

-- 2. Herencia: periodista (comparte PK con usuario)
CREATE TABLE periodista (
    id_usuario INT PRIMARY KEY,
    especialidad VARCHAR(100),
    rut VARCHAR(20) UNIQUE NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario) ON DELETE CASCADE
);

-- 3. Herencia: lector (comparte PK con usuario)
CREATE TABLE lector (
    id_usuario INT PRIMARY KEY,
    fecha_registro DATE NOT NULL DEFAULT (CURRENT_DATE),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario) ON DELETE CASCADE
);

-- 4. Categoría
CREATE TABLE categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT
);

-- 5. Etiqueta
CREATE TABLE etiqueta (
    id_etiqueta INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL
);

-- 6. Noticia (estados: borrador, en_revision, publicada, archivada)
CREATE TABLE noticia (
    id_noticia INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    contenido TEXT NOT NULL,
    fecha_creacion DATE NOT NULL DEFAULT (CURRENT_DATE),
    fecha_publicacion DATE,
    estado VARCHAR(30) NOT NULL DEFAULT 'borrador',
    id_periodista INT NOT NULL,
    FOREIGN KEY (id_periodista) REFERENCES periodista(id_usuario) ON DELETE CASCADE
);

-- 7. Recurso
CREATE TABLE recurso (
    id_recurso INT AUTO_INCREMENT PRIMARY KEY,
    url VARCHAR(500) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    id_noticia INT NOT NULL,
    FOREIGN KEY (id_noticia) REFERENCES noticia(id_noticia) ON DELETE CASCADE
);

-- 8. Comentario
CREATE TABLE comentario (
    id_comentario INT AUTO_INCREMENT PRIMARY KEY,
    contenido TEXT NOT NULL,
    fecha DATE NOT NULL DEFAULT (CURRENT_DATE),
    id_lector INT NOT NULL,
    id_noticia INT NOT NULL,
    FOREIGN KEY (id_lector) REFERENCES lector(id_usuario) ON DELETE CASCADE,
    FOREIGN KEY (id_noticia) REFERENCES noticia(id_noticia) ON DELETE CASCADE
);

-- 9. Relación N:M noticia - categoría
CREATE TABLE noticia_categoria (
    id_noticia INT NOT NULL,
    id_categoria INT NOT NULL,
    PRIMARY KEY (id_noticia, id_categoria),
    FOREIGN KEY (id_noticia) REFERENCES noticia(id_noticia) ON DELETE CASCADE,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria) ON DELETE CASCADE
);

-- 10. Relación N:M noticia - etiqueta
CREATE TABLE noticia_etiqueta (
    id_noticia INT NOT NULL,
    id_etiqueta INT NOT NULL,
    PRIMARY KEY (id_noticia, id_etiqueta),
    FOREIGN KEY (id_noticia) REFERENCES noticia(id_noticia) ON DELETE CASCADE,
    FOREIGN KEY (id_etiqueta) REFERENCES etiqueta(id_etiqueta) ON DELETE CASCADE
);
