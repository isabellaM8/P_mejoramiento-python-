
CREATE DATABASE ventas_db;

-- Conectarse a la base de datos
\c ventas_db;

CREATE TABLE clientes (
    id_cliente SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    ciudad VARCHAR(50),
    telefono VARCHAR(20)
);

CREATE TABLE productos (
    id_producto SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    precio NUMERIC(10,2),
    stock INTEGER
);

CREATE TABLE facturas (
    id_factura SERIAL PRIMARY KEY,
    id_cliente INTEGER REFERENCES clientes(id_cliente),
    fecha DATE,
    total NUMERIC(10,2)
);

CREATE TABLE detalle_factura (
    id_detalle SERIAL PRIMARY KEY,
    id_factura INTEGER REFERENCES facturas(id_factura),
    id_producto INTEGER REFERENCES productos(id_producto),
    cantidad INTEGER,
    subtotal NUMERIC(10,2)
);

INSERT INTO clientes (nombre, ciudad, telefono) VALUES
('Ana Lopez', 'Popayán', '3001111111'),
('Luis Perez', 'Cali', '3002222222'),
('Maria Gomez', 'Bogotá', '3003333333');

INSERT INTO productos (nombre, precio, stock) VALUES
('Mouse', 45000, 20),
('Teclado', 80000, 15),
('Monitor', 650000, 5);

INSERT INTO facturas (id_cliente, fecha, total) VALUES
(1, '2026-05-01', 125000),
(2, '2026-05-03', 650000);

INSERT INTO detalle_factura (id_factura, id_producto, cantidad, subtotal) VALUES
(1, 1, 1, 45000),
(1, 2, 1, 80000),
(2, 3, 1, 650000);
