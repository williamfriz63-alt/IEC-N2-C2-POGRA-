USE plataforma_de_noticias;

INSERT INTO noticia (titulo, contenido, fecha_creacion, fecha_publicacion, estado, id_periodista) VALUES
(
    'Avances en Inteligencia Artificial 2026',
    'Detalles e impacto de las nuevas herramientas de automatización en la industria chilena y mundial.',
    STR_TO_DATE('01/10/2026', '%d/%m/%Y'),
    STR_TO_DATE('02/10/2026', '%d/%m/%Y'),
    'publicada',
    (SELECT id_usuario FROM usuario WHERE email = 'alopez@noticias.cl')
),
(
    'Claves del nuevo proyecto de reforma económica',
    'Análisis de los principales puntos del proyecto que se discute en el Congreso y su efecto en el empleo.',
    STR_TO_DATE('04/10/2026', '%d/%m/%Y'),
    STR_TO_DATE('05/10/2026', '%d/%m/%Y'),
    'publicada',
    (SELECT id_usuario FROM usuario WHERE email = 'cmendoza@noticias.cl')
),
(
    'Ciberseguridad: tendencias para 2027',
    'Borrador sobre las amenazas y herramientas de defensa que marcarán el próximo año.',
    STR_TO_DATE('10/10/2026', '%d/%m/%Y'),
    NULL,
    'borrador',
    (SELECT id_usuario FROM usuario WHERE email = 'alopez@noticias.cl')
);
