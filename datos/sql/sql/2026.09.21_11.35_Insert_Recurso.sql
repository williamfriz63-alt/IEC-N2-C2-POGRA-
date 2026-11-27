USE plataforma_de_noticias;

INSERT INTO recurso (url, tipo, id_noticia) VALUES
(
    'https://noticias.cl/imagenes/ia-2026.jpg',
    'Imagen',
    (SELECT id_noticia FROM noticia WHERE titulo LIKE '%Inteligencia Artificial%' LIMIT 1)
),
(
    'https://noticias.cl/videos/demostracion-ia.mp4',
    'Video',
    (SELECT id_noticia FROM noticia WHERE titulo LIKE '%Inteligencia Artificial%' LIMIT 1)
);
