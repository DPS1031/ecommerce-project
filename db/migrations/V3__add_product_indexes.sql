-- V3__add_product_indexes.sql
-- Descripción: Crea indices faltantes para facilitar el filtrado
-- Autor: [David]
-- Fecha: [06/02/26]

CREATE INDEX idx_products_name ON products(name);
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_is_active ON products(is_active);
CREATE INDEX idx_products_created_on ON products(created_at DESC);