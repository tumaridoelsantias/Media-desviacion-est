-- Crear base de datos
CREATE DATABASE IF NOT EXISTS estadistica
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_general_ci;

-- Usar la base de datos
USE estadistica;

-- Crear tabla para los valores de la columna 1
DROP TABLE IF EXISTS valores;
CREATE TABLE valores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero DECIMAL(10,2) NOT NULL
);

-- Insertar datos de prueba (columna 1)
INSERT INTO valores (numero) VALUES
(160),
(591),
(114),
(229),
(230),
(270),
(128),
(1657),
(624),
(1503);

-- Crear tabla para los valores de la columna 2
DROP TABLE IF EXISTS valores_col2;
CREATE TABLE valores_col2 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero DECIMAL(10,2) NOT NULL
);

-- Insertar datos de prueba (columna 2)
INSERT INTO valores_col2 (numero) VALUES
(15.0),
(69.9),
(6.5),
(22.4),
(28.4),
(65.9),
(19.4),
(198.7),
(38.8),
(138.2);
