USE plataforma_de_noticias;

-- Contraseña de DEMOSTRACIÓN para los 4 usuarios: Noticias2026!
-- Se guarda como hash bcrypt (nunca en texto plano).
INSERT INTO usuario (nombre, email, contrasena) VALUES
('Carlos Mendoza', 'cmendoza@noticias.cl', '$2b$12$Nq9tVreJwf/Be/LdRX5Ueuf2gBTv3Iuf2qUw830gH3K3fkSTM3nVC'),
('Andrea López', 'alopez@noticias.cl', '$2b$12$0YcS23nLIG3ZCjt/act1gu9mrUBbXkGs/R/fPrlFI/TKX3rMngl.K'),
('Juan Pérez', 'jperez@gmail.com', '$2b$12$VPGTRdjI2hGq/hXkoYx4.uQ21f9wizh6WYOC6n.lBifVR/0f6XNGu'),
('María González', 'mgonzalez@gmail.com', '$2b$12$fD2UBIkaAiYjMLIq9mooeu7Ko4b1KlWSqapxep5G/KPtBD1PpoU.S');
