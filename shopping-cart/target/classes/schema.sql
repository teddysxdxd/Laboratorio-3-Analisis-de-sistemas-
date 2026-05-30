-- Este archivo es opcional ya que JPA creará las tablas automáticamente
-- Solo se ejecutará si la base de datos está vacía

CREATE TABLE IF NOT EXISTS producto (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    descripcion VARCHAR(255),
    precio DOUBLE NOT NULL,
    stock INT NOT NULL
);

CREATE TABLE IF NOT EXISTS carrito (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    session_id VARCHAR(255),
    total DOUBLE DEFAULT 0.0
);

CREATE TABLE IF NOT EXISTS item_carrito (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    carrito_id BIGINT,
    producto_id BIGINT,
    cantidad INT,
    subtotal DOUBLE,
    FOREIGN KEY (carrito_id) REFERENCES carrito(id),
    FOREIGN KEY (producto_id) REFERENCES producto(id)
);

CREATE TABLE IF NOT EXISTS pedido (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    numero_orden VARCHAR(255),
    fecha DATETIME,
    total DOUBLE,
    metodo_pago VARCHAR(50),
    estado VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS detalle_pedido (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    pedido_id BIGINT,
    producto_nombre VARCHAR(255),
    cantidad INT,
    precio DOUBLE,
    subtotal DOUBLE,
    FOREIGN KEY (pedido_id) REFERENCES pedido(id)
);