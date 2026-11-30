-- Project: AWS Dynamic Textbook Catalogue
-- Company: Hiddekel-Pishon Trading Company Limited
-- Database Engine: Amazon RDS MySQL
-- Purpose: Recreate the textbook catalogue database

CREATE DATABASE IF NOT EXISTS textbook_catalogue
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

USE textbook_catalogue;

CREATE TABLE IF NOT EXISTS books (
    book_id INT NOT NULL AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    publisher VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (book_id)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;
