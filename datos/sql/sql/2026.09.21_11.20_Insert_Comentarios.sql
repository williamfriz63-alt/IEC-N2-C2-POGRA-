USE plataforma_de_noticias;

INSERT INTO comentario (contenido, fecha, id_lector, id_noticia) VALUES
(
    'Excelente artículo sobre IA, muy completo.',
    STR_TO_DATE('03/10/2026', '%d/%m/%Y'),
    (SELECT id_usuario FROM usuario WHERE email = 'jperez@gmail.com'),
    (SELECT id_noticia FROM noticia WHERE titulo LIKE '%Inteligencia Artificial%' LIMIT 1)
),
(
    'Me gustaría ver más datos sobre el impacto en el empleo.',
    STR_TO_DATE('06/10/2026', '%d/%m/%Y'),
    (SELECT id_usuario FROM usuario WHERE email = 'mgonzalez@gmail.com'),
    (SELECT id_noticia FROM noticia WHERE titulo LIKE '%reforma económica%' LIMIT 1)
);
