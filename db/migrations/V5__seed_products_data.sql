-- V5__seed_products_data.sql
-- Descripción: Agrega productos a las tablas como prueba
-- Autor: [David]
-- Fecha: [10/02/26]

INSERT INTO products (name, description, price, stock, image_url, user_id) VALUES
    ('Laptop HP Pavilion', 'Laptop 15.6" Intel Core i5, 8GB RAM, 256GB SSD', 799.99, 50, '/images/laptop-hp.jpg', 1),
    ('Mouse Logitech MX', 'Mouse inalámbrico ergonómico', 79.99, 100, '/images/mouse-logitech.jpg', 1),
    ('Teclado Mecánico RGB', 'Teclado gaming con switches Cherry MX', 129.99, 75, '/images/keyboard-rgb.jpg', 1),
    ('Monitor Samsung 27"', 'Monitor IPS 4K 60Hz', 349.99, 30, '/images/monitor-samsung.jpg', 1),
    ('Webcam Logitech C920', 'Webcam Full HD 1080p', 69.99, 80, '/images/webcam-logitech.jpg', 1);