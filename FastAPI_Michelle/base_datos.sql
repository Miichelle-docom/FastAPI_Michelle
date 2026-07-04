CREATE TABLE clientes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL,
    telefono TEXT
);

CREATE TABLE facturas (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL,
    fecha TEXT,
    total REAL,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id)
);

CREATE TABLE transacciones (
    id INTEGER PRIMARY KEY,
    factura_id INTEGER NOT NULL,
    metodo_pago TEXT,
    estado TEXT,
    FOREIGN KEY(factura_id) REFERENCES facturas(id)
);