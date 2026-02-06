-- SmartShopDB Seed Data
-- This script populates the database with sample data for demonstration

-- Insert Customers
INSERT INTO customers (email, full_name, phone, address) VALUES
('john.doe@email.com', 'John Doe', '+1-555-0101', '123 Main St, New York, NY 10001'),
('jane.smith@email.com', 'Jane Smith', '+1-555-0102', '456 Oak Ave, Los Angeles, CA 90001'),
('bob.johnson@email.com', 'Bob Johnson', '+1-555-0103', '789 Pine Rd, Chicago, IL 60601'),
('alice.williams@email.com', 'Alice Williams', '+1-555-0104', '321 Elm St, Houston, TX 77001'),
('charlie.brown@email.com', 'Charlie Brown', '+1-555-0105', '654 Maple Dr, Phoenix, AZ 85001'),
('diana.davis@email.com', 'Diana Davis', '+1-555-0106', '987 Cedar Ln, Philadelphia, PA 19101'),
('edward.miller@email.com', 'Edward Miller', '+1-555-0107', '147 Birch Ct, San Antonio, TX 78201'),
('fiona.wilson@email.com', 'Fiona Wilson', '+1-555-0108', '258 Spruce Way, San Diego, CA 92101'),
('george.moore@email.com', 'George Moore', '+1-555-0109', '369 Willow Pl, Dallas, TX 75201'),
('hannah.taylor@email.com', 'Hannah Taylor', '+1-555-0110', '741 Ash Blvd, San Jose, CA 95101'),
('ian.anderson@email.com', 'Ian Anderson', '+1-555-0111', '852 Poplar St, Austin, TX 78701'),
('julia.thomas@email.com', 'Julia Thomas', '+1-555-0112', '963 Hickory Ave, Jacksonville, FL 32099'),
('kevin.jackson@email.com', 'Kevin Jackson', '+1-555-0113', '159 Walnut Rd, Fort Worth, TX 76101'),
('laura.white@email.com', 'Laura White', '+1-555-0114', '357 Chestnut Dr, Columbus, OH 43085'),
('michael.harris@email.com', 'Michael Harris', '+1-555-0115', '486 Sycamore Ln, Charlotte, NC 28201');

-- Insert Products
INSERT INTO products (sku, name, description, price, stock_quantity, category, is_active) VALUES
('ELEC-001', 'Wireless Mouse', 'Ergonomic wireless mouse with USB receiver', 29.99, 150, 'Electronics', true),
('ELEC-002', 'Mechanical Keyboard', 'RGB backlit mechanical gaming keyboard', 89.99, 75, 'Electronics', true),
('ELEC-003', 'USB-C Hub', '7-in-1 USB-C hub with HDMI and card reader', 49.99, 100, 'Electronics', true),
('ELEC-004', 'Webcam HD', '1080p HD webcam with built-in microphone', 59.99, 80, 'Electronics', true),
('ELEC-005', 'Bluetooth Headphones', 'Noise-canceling over-ear headphones', 149.99, 60, 'Electronics', true),
('ELEC-006', 'Portable SSD 1TB', 'External solid state drive 1TB', 119.99, 45, 'Electronics', true),
('ELEC-007', 'Monitor 27"', '27-inch 4K UHD monitor', 399.99, 30, 'Electronics', true),
('ELEC-008', 'Laptop Stand', 'Adjustable aluminum laptop stand', 39.99, 120, 'Electronics', true),
('OFF-001', 'Notebook A5', 'Hardcover ruled notebook 200 pages', 12.99, 200, 'Office Supplies', true),
('OFF-002', 'Pen Set', 'Premium ballpoint pen set of 10', 19.99, 150, 'Office Supplies', true),
('OFF-003', 'Desk Organizer', 'Bamboo desk organizer with compartments', 34.99, 90, 'Office Supplies', true),
('OFF-004', 'Sticky Notes Pack', 'Multicolor sticky notes 12 pads', 8.99, 250, 'Office Supplies', true),
('OFF-005', 'File Folders', 'Letter size file folders pack of 25', 14.99, 180, 'Office Supplies', true),
('OFF-006', 'Stapler Heavy Duty', 'Metal heavy duty stapler', 24.99, 100, 'Office Supplies', true),
('HOME-001', 'Coffee Maker', '12-cup programmable coffee maker', 79.99, 50, 'Home & Kitchen', true),
('HOME-002', 'Blender', 'High-speed blender 1000W', 99.99, 40, 'Home & Kitchen', true),
('HOME-003', 'Air Fryer', '5.8 quart digital air fryer', 129.99, 35, 'Home & Kitchen', true),
('HOME-004', 'Vacuum Cleaner', 'Cordless stick vacuum cleaner', 199.99, 25, 'Home & Kitchen', true),
('HOME-005', 'Toaster Oven', '6-slice convection toaster oven', 89.99, 45, 'Home & Kitchen', true),
('BOOK-001', 'Python Programming', 'Learn Python programming from scratch', 39.99, 100, 'Books', true),
('BOOK-002', 'Database Design', 'Comprehensive guide to database design', 49.99, 80, 'Books', true),
('BOOK-003', 'Web Development', 'Modern web development with React', 44.99, 90, 'Books', true),
('BOOK-004', 'Data Science Handbook', 'Practical data science with Python', 54.99, 70, 'Books', true),
('SPORT-001', 'Yoga Mat', 'Non-slip exercise yoga mat', 29.99, 120, 'Sports', true),
('SPORT-002', 'Dumbbell Set', 'Adjustable dumbbell set 5-25 lbs', 149.99, 40, 'Sports', true),
('SPORT-003', 'Resistance Bands', 'Set of 5 resistance bands', 24.99, 150, 'Sports', true),
('SPORT-004', 'Jump Rope', 'Speed jump rope with counter', 14.99, 200, 'Sports', true),
('SPORT-005', 'Water Bottle', 'Insulated stainless steel 32oz', 19.99, 180, 'Sports', true);

-- Note: Orders and order_items will be created through the application
-- to demonstrate the triggers working properly. However, here are some sample orders:

-- Sample Order 1
INSERT INTO orders (customer_id, order_number, status, total_amount, order_date) 
VALUES (1, 'ORD-20260201120000', 'completed', 0, '2026-02-01 12:00:00');

INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
VALUES 
(1, 1, 2, 29.99, 59.98),
(1, 9, 3, 12.99, 38.97);

-- Sample Order 2
INSERT INTO orders (customer_id, order_number, status, total_amount, order_date)
VALUES (2, 'ORD-20260201140000', 'processing', 0, '2026-02-01 14:00:00');

INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
VALUES 
(2, 2, 1, 89.99, 89.99),
(2, 3, 1, 49.99, 49.99),
(2, 8, 2, 39.99, 79.98);

-- Sample Order 3
INSERT INTO orders (customer_id, order_number, status, total_amount, order_date)
VALUES (3, 'ORD-20260202090000', 'completed', 0, '2026-02-02 09:00:00');

INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
VALUES 
(3, 5, 1, 149.99, 149.99),
(3, 6, 1, 119.99, 119.99);

-- Sample Order 4
INSERT INTO orders (customer_id, order_number, status, total_amount, order_date)
VALUES (4, 'ORD-20260202150000', 'pending', 0, '2026-02-02 15:00:00');

INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
VALUES 
(4, 15, 1, 79.99, 79.99),
(4, 24, 1, 29.99, 29.99);

-- Sample Order 5
INSERT INTO orders (customer_id, order_number, status, total_amount, order_date)
VALUES (5, 'ORD-20260203100000', 'completed', 0, '2026-02-03 10:00:00');

INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
VALUES 
(5, 7, 1, 399.99, 399.99),
(5, 1, 1, 29.99, 29.99),
(5, 8, 1, 39.99, 39.99);

-- Sample Payments
INSERT INTO payments (order_id, payment_method, amount, status, transaction_id, payment_date)
VALUES 
(1, 'credit_card', 98.95, 'completed', 'TXN-001-20260201', '2026-02-01 12:05:00'),
(3, 'paypal', 269.98, 'completed', 'TXN-003-20260202', '2026-02-02 09:10:00'),
(5, 'credit_card', 469.97, 'completed', 'TXN-005-20260203', '2026-02-03 10:15:00');

-- The triggers should have automatically updated:
-- 1. Product stock quantities (reduced by order quantities)
-- 2. Order total amounts (calculated from order items)
