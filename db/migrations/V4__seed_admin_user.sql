-- V4__seed_admin_user.sql
-- Descripción: Crea el usuario administrador por defecto
-- NOTA: La contraseña está hasheada con bcrypt
-- Contraseña original: admin123
-- Autor: [David]
-- Fecha: [09/02/26]

INSERT INTO users (email, name, hashed_password, role)
VALUES (
        'admin@ecommerce.com',
        'Administrador',
        '$2a$08$TVv4ARo34q6v3DyRnDNFres.AiWH7pvkY/mvSuWElnsfztFhYrGXK', -- admin123
        'admin'
    );

-- Creacion de usuario comun de prueba
INSERT INTO users (email, name, hashed_password, role)
VALUES (
        'David@ecommerce.com',
        'David',
        '$2b$12$zift3zAJcYj6aDHySjbOd./EpUaSooOs3ZCEhIVwpRj152OfGHhGO', --David123
        'admin'
    );
