-- V2__create_products_table.sql
-- Descripción: Crea la tabla principal de productos
-- Autor: [David]
-- Fecha: [04/02/26]
-- Creacion tabla de productos
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0,
    category VARCHAR(255) NOT NULL,
    image_url VARCHAR(500),
    is_active BOOLEAN DEFAULT true,
    user_id INTEGER NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_products_users FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT chk_products_price CHECK (price >= 0),
    CONSTRAINT chk_products_stock CHECK (stock >= 0)
);
-- Creacion de trigger para la funcion updated_at (Activacion cada que se realiza un cambio dentro de la bd)
CREATE TRIGGER update_products_updated_at BEFORE
UPDATE ON products FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();