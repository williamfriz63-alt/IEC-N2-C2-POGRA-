-- Usuario de la aplicación con privilegios mínimos (NO usar root en el .env).
-- Cambie la contraseña antes de ejecutar y úsela en el archivo .env
CREATE USER IF NOT EXISTS 'noticias_app'@'localhost' IDENTIFIED BY 'CambiarEstaClave123!';

GRANT SELECT, INSERT, UPDATE, DELETE ON plataforma_de_noticias.* TO 'noticias_app'@'localhost';

FLUSH PRIVILEGES;
