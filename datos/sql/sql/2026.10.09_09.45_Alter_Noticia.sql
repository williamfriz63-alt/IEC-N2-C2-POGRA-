USE plataforma_de_noticias;

ALTER TABLE noticia ADD COLUMN resumen VARCHAR(255) NULL AFTER contenido;
ALTER TABLE noticia ADD COLUMN visitas INT NOT NULL DEFAULT 0;

UPDATE noticia SET resumen = 'Cómo la automatización está cambiando la industria.'
WHERE titulo LIKE '%Inteligencia Artificial%';
UPDATE noticia SET resumen = 'Los puntos centrales de la reforma y su efecto en el empleo.'
WHERE titulo LIKE '%reforma económica%';
