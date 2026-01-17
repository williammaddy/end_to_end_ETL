CREATE DATABASE etl_project;

USE etl_project;

drop table customer_data;
CREATE TABLE customer_data(
	customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50)
);

CREATE TABLE product_data(
	product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    price INT
);
SELECT*FROM customer_data;
select*from product_data;