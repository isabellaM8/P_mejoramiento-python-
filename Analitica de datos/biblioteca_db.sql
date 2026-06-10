
CREATE DATABASE biblioteca_db;

-- Conectarse a la base de datos
\c biblioteca_db;

CREATE TABLE usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    correo VARCHAR(100),
    telefono VARCHAR(20)
);

CREATE TABLE libros (
    id_libro SERIAL PRIMARY KEY,
    titulo VARCHAR(150),
    autor VARCHAR(100),
    categoria VARCHAR(50),
    disponible BOOLEAN
);

CREATE TABLE prestamos (
    id_prestamo SERIAL PRIMARY KEY,
    id_usuario INTEGER REFERENCES usuarios(id_usuario),
    id_libro INTEGER REFERENCES libros(id_libro),
    fecha_prestamo DATE,
    fecha_devolucion DATE
);

INSERT INTO usuarios (nombre, correo, telefono) VALUES
('Ana Lopez', 'ana@gmail.com', '3001111111'),
('Luis Perez', 'luis@gmail.com', '3002222222'),
('Carlos Ruiz', 'carlos@gmail.com', '3003333333');

INSERT INTO libros (titulo, autor, categoria, disponible) VALUES
('Python Básico', 'Juan Torres', 'Programación', TRUE),
('SQL Avanzado', 'Laura Díaz', 'Bases de Datos', FALSE),
('Machine Learning', 'Pedro Gómez', 'IA', TRUE);

INSERT INTO prestamos (id_usuario, id_libro, fecha_prestamo, fecha_devolucion) VALUES
(1, 2, '2026-05-01', '2026-05-10'),
(2, 1, '2026-05-05', '2026-05-12');
