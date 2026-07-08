CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    category TEXT NOT NULL,
    rating NUMERIC(3, 2) NOT NULL,
    total_reviews INTEGER NOT NULL,
    load_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
