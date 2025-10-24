-- Crea la tabla PROFESOR (solo campos de tus .txt) + PK autoincrement
CREATE TABLE IF NOT EXISTS profesor (
  profesor_id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  dni VARCHAR(15) NOT NULL UNIQUE,
  email VARCHAR(150) NOT NULL UNIQUE,
  telefono VARCHAR(20),
  especialidad VARCHAR(100),
  titulo_academico VARCHAR(150)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Índices útiles (opcionales)
CREATE INDEX IF NOT EXISTS idx_profesor_apellido ON profesor(apellido);
