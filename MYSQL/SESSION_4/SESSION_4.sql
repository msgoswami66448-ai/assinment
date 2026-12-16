CREATE DATABASE kirana_store;
USE kirana_store;
SHOW TABLES;
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    unit_price DECIMAL(10,2),
    stock_qty INT,
    expiry_date DATE,
    supplier_id INT
);
INSERT INTO products VALUES
(1, 'Amul Milk', 'Dairy', 30, 100, '2027-01-10', 101),
(2, 'Amul Butter', 'Dairy', 55, 50, '2027-02-15', 101),
(3, 'Parle G', 'Biscuits', 10, 200, '2027-03-10', 102),
(4, 'Good Day', 'Biscuits', 20, 150, '2027-04-10', 102),
(5, 'Tata Salt', 'Grocery', 25, 80, '2028-01-01', 103),
(6, 'Fortune Oil', 'Grocery', 150, 40, '2027-05-10', 103),
(7, 'Maggi', 'Snacks', 15, 120, '2027-06-10', 104),
(8, 'Lays', 'Snacks', 20, 100, '2027-07-10', 104),
(9, 'Coca Cola', 'Beverages', 40, 60, '2027-08-10', 105),
(10, 'Pepsi', 'Beverages', 40, 70, '2027-09-10', 105),
(11, 'Nescafe', 'Beverages', 120, 30, '2027-10-10', 106),
(12, 'Surf Excel', 'Cleaning', 110, 45, '2028-01-10', 106),
(13, 'Vim Bar', 'Cleaning', 10, 90, '2028-02-10', 107),
(14, 'Amul Cheese', 'Dairy', 100, 35, '2027-11-10', 101),
(15, 'Oreo', 'Biscuits', 30, 80, '2027-12-10', 102),
(16, 'Kurkure', 'Snacks', 20, 110, '2027-12-15', 104),
(17, 'Aashirvaad Atta', 'Grocery', 250, 25, '2028-03-10', 103),
(18, 'Red Bull', 'Beverages', 125, 20, '2027-12-20', 105),
(19, 'Harpic', 'Cleaning', 95, 55, '2028-04-10', 107),
(20, 'Paneer', 'Dairy', 90, 40, '2027-12-25', 108),
(21, 'Marie Gold', 'Biscuits', 15, 130, '2028-05-10', 102);
SELECT * FROM products;
SELECT product_name, category, unit_price
FROM products;
SELECT
    product_name AS item,
    unit_price AS price_inr,
    unit_price * stock_qty AS stock_value_inr
FROM products
LIMIT 5;
-- Returns 6 unique categories
SELECT DISTINCT category
FROM products;
-- Returns 9 unique category and supplier_id pairs
SELECT DISTINCT category, supplier_id
FROM products;
/*
Query 3: Stock Value

Expected 5 rows:

Amul Milk    | 30.00 | 3000.00
Amul Butter  | 55.00 | 2750.00
Parle G      | 10.00 | 2000.00
Good Day     | 20.00 | 3000.00
Tata Salt    | 25.00 | 2000.00
*/

SELECT
    product_name AS item,
    unit_price AS price_inr,
    unit_price * stock_qty AS stock_value_inr
FROM products
LIMIT 5;
-- error qury in the script 
-- SELECT product_nam -- not perpr name call at stament 
-- FROM products;
-- fix qury is in below 

SELECT product_name -- fix name hear 
FROM products;
/*
SELECT product_name category unit_price -- comma (,) missing in the cllumon calling time 
FROM products;
*/
-- fix qury 
SELECT product_name, category, unit_price
FROM products;
-- missing froom key word qury 
/*
SELECT product_name, category
WHERE category = 'Dairy';
*/
SELECT product_name, category
FROM products
WHERE category = 'Dairy';
