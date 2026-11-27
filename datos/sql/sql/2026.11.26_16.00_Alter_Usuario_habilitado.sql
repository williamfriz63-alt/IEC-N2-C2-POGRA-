USE plataforma_de_noticias;

-- Permite deshabilitar usuarios sin borrarlos (borrado lógico)
ALTER TABLE usuario ADD COLUMN habilitado TINYINT(1) NOT NULL DEFAULT 1;
