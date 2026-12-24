
# Week 7 Assignment: Database Design and Normalization

## Project Overview
This project demonstrates First Normal Form (1NF) and Second Normal Form (2NF) using SQL.

## Question 1: First Normal Form
The original ProductDetail table contained multiple products in one column.

I created ProductDetail_1NF to ensure that each row contains only one product per order.

## Question 2: Second Normal Form
The original OrderDetails table had a partial dependency because CustomerName depended only on OrderID.

I separated the information into two tables:

- Orders: Stores OrderID and CustomerName.
- OrderItems: Stores OrderID, Product and Quantity.

A primary key and foreign key maintain the relationship between the tables.

## Tools Used
- MySQL Workbench
- SQL
- Visual Studio Code

## How to Run
1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Open answer.sql.
4. Execute the SQL statements.
5. Check the results.

## Submission
Repository name: week-7-database-design-normalization
