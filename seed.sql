-- Project: AWS Dynamic Textbook Catalogue
-- Purpose: Populate the database with demonstration data
-- Prices and stock quantities are sample values

USE textbook_catalogue;

INSERT INTO books (book_id, title, publisher, price, stock)
VALUES
(1, 'Cambridge Primary Mathematics Learner Book 1', 'Cambridge University Press', 12500.00, 75),
(2, 'Cambridge Primary English Learner Book 2', 'Cambridge University Press', 15000.00, 120),
(3, 'Cambridge Primary Science Learner Book 3', 'Cambridge University Press', 14500.00, 100),
(4, 'Cambridge Lower Secondary Mathematics 7', 'Cambridge University Press', 18500.00, 80),
(5, 'Cambridge IGCSE Biology Coursebook', 'Cambridge University Press', 28500.00, 260),
(6, 'Cambridge IGCSE Chemistry Coursebook', 'Cambridge University Press', 27500.00, 75);
