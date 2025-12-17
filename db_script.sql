-- Database schema for stationery sales system

-- Categories
CREATE TABLE store_category (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- Manufacturers
CREATE TABLE store_manufacturer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- Suppliers
CREATE TABLE store_supplier (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- Products
CREATE TABLE store_product (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    article VARCHAR(50) NOT NULL UNIQUE,
    name VARCHAR(200) NOT NULL,
    unit VARCHAR(20) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    discount DECIMAL(5,2) NOT NULL DEFAULT 0,
    quantity INTEGER UNSIGNED NOT NULL CHECK (quantity >= 0),
    description TEXT NOT NULL,
    photo VARCHAR(100) NULL,
    category_id BIGINT NOT NULL REFERENCES store_category (id),
    manufacturer_id BIGINT NOT NULL REFERENCES store_manufacturer (id),
    supplier_id BIGINT NOT NULL REFERENCES store_supplier (id)
);

-- User Profiles
CREATE TABLE store_userprofile (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role VARCHAR(10) NOT NULL,
    user_id INTEGER NOT NULL UNIQUE REFERENCES auth_user (id)
);

-- Orders
CREATE TABLE store_order (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at DATETIME NOT NULL,
    user_id INTEGER NOT NULL REFERENCES auth_user (id)
);

-- Order Items
CREATE TABLE store_orderitem (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quantity INTEGER UNSIGNED NOT NULL CHECK (quantity >= 0),
    price DECIMAL(10,2) NOT NULL,
    order_id BIGINT NOT NULL REFERENCES store_order (id),
    product_id BIGINT NOT NULL REFERENCES store_product (id)
);

-- Indexes
CREATE INDEX store_product_category_id ON store_product (category_id);
CREATE INDEX store_product_manufacturer_id ON store_product (manufacturer_id);
CREATE INDEX store_product_supplier_id ON store_product (supplier_id);
CREATE INDEX store_order_user_id ON store_order (user_id);
CREATE INDEX store_orderitem_order_id ON store_orderitem (order_id);
CREATE INDEX store_orderitem_product_id ON store_orderitem (product_id);

-- Sample data inserts (excerpt)
INSERT INTO store_category (name) VALUES ('Письменные принадлежности');
INSERT INTO store_manufacturer (name) VALUES ('ErichKrause');
INSERT INTO store_supplier (name) VALUES ('ОфисМир');
INSERT INTO store_product (article, name, unit, price, discount, quantity, description, photo, category_id, manufacturer_id, supplier_id)
VALUES ('K1001', 'Ручка шариковая синяя', 'шт.', 25.00, 0.00, 150, 'Ручка шариковая, синие чернила, пластиковый корпус', 'pen1.jpg', 1, 1, 1);
-- ... (other inserts would follow)
