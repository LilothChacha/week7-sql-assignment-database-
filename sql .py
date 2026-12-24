from pathlib import Path
import zipfile

base = Path("/mnt/data/week-7-database-design-normalization")
base.mkdir(parents=True, exist_ok=True)

sql = """-- Week 7 Assignment: Database Design and Normalization
-- MySQL
-- Run this script in a test database. It recreates the assignment tables.

-- =========================================================
-- QUESTION 1: ACHIEVING FIRST NORMAL FORM (1NF)
-- =========================================================

-- Each row stores one product for one order.
-- The composite primary key prevents the same product from
-- being entered more than once for the same order.

DROP TABLE IF EXISTS ProductDetail_1NF;

CREATE TABLE ProductDetail_1NF (
    OrderID INT NOT NULL,
    CustomerName VARCHAR(100) NOT NULL,
    Product VARCHAR(100) NOT NULL,
    PRIMARY KEY (OrderID, Product)
) ENGINE=InnoDB;

INSERT INTO ProductDetail_1NF (OrderID, CustomerName, Product)
VALUES
    (101, 'John Doe', 'Laptop'),
    (101, 'John Doe', 'Mouse'),
    (102, 'Jane Smith', 'Tablet'),
    (102, 'Jane Smith', 'Keyboard'),
    (102, 'Jane Smith', 'Mouse'),
    (103, 'Emily Clark', 'Phone');

-- View the 1NF result.
SELECT OrderID, CustomerName, Product
FROM ProductDetail_1NF
ORDER BY OrderID, Product;


-- =========================================================
-- QUESTION 2: ACHIEVING SECOND NORMAL FORM (2NF)
-- =========================================================

-- Partial dependency in the original table:
-- CustomerName depends on OrderID alone, not on the full
-- composite key (OrderID, Product).
--
-- Move order-level information into Orders.
-- Keep product and quantity information in OrderItems.

DROP TABLE IF EXISTS OrderItems;
DROP TABLE IF EXISTS Orders;

CREATE TABLE Orders (
    OrderID INT NOT NULL,
    CustomerName VARCHAR(100) NOT NULL,
    PRIMARY KEY (OrderID)
) ENGINE=InnoDB;

CREATE TABLE OrderItems (
    OrderID INT NOT NULL,
    Product VARCHAR(100) NOT NULL,
    Quantity INT NOT NULL,
    PRIMARY KEY (OrderID, Product),
    CONSTRAINT fk_orderitems_orders
        FOREIGN KEY (OrderID)
        REFERENCES Orders (OrderID),
    CONSTRAINT chk_orderitems_quantity
        CHECK (Quantity > 0)
) ENGINE=InnoDB;

-- Insert each order once.
INSERT INTO Orders (OrderID, CustomerName)
VALUES
    (101, 'John Doe'),
    (102, 'Jane Smith'),
    (103, 'Emily Clark');

-- Insert each product and its quantity for the related order.
INSERT INTO OrderItems (OrderID, Product, Quantity)
VALUES
    (101, 'Laptop', 2),
    (101, 'Mouse', 1),
    (102, 'Tablet', 3),
    (102, 'Keyboard', 1),
    (102, 'Mouse', 2),
    (103, 'Phone', 1);

-- View the normalized order and item information.
SELECT
    o.OrderID,
    o.CustomerName,
    oi.Product,
    oi.Quantity
FROM Orders AS o
INNER JOIN OrderItems AS oi
    ON o.OrderID = oi.OrderID
ORDER BY o.OrderID, oi.Product;
"""

readme = """# Week 7 Assignment: Database Design and Normalization

## Project overview
This project contains the SQL solutions for Questions 1 and 2. It demonstrates how to organize data into First Normal Form (1NF) and Second Normal Form (2NF) using MySQL.

## Files
- `answer.sql` — all SQL statements for both questions, including table creation, sample data, and SELECT statements to check the results.

## Question 1: First Normal Form (1NF)
The original `Products` column contains multiple products in one cell. The `ProductDetail_1NF` table stores one product per row. Its composite primary key is `(OrderID, Product)`.

## Question 2: Second Normal Form (2NF)
In the original table, `CustomerName` depends on `OrderID` alone, rather than on the full composite key `(OrderID, Product)`. This is a partial dependency.

The data is separated into:
- `Orders`: stores each `OrderID` and its `CustomerName`.
- `OrderItems`: stores each product and quantity for an order.

`OrderItems.OrderID` is a foreign key referencing `Orders.OrderID`. The primary key of `OrderItems` is `(OrderID, Product)`.

## How to run in MySQL Workbench
1. Open MySQL Workbench and connect to your MySQL server.
2. Create or select a practice database, for example by running `CREATE DATABASE week7_normalization; USE week7_normalization;`.
3. Open `answer.sql` (File → Open SQL Script).
4. Execute the script using the lightning-bolt button.
5. Check the result grids from the two SELECT statements.

**Note:** The script drops and recreates only the assignment tables `ProductDetail_1NF`, `OrderItems`, and `Orders`. Run it in a practice database, not a database containing important data. MySQL versions before 8.0.16 may parse but not enforce CHECK constraints.

## GitHub submission
1. Extract the downloaded ZIP file.
2. Sign in to GitHub and create a repository named `week-7-database-design-normalization`.
3. Upload `answer.sql` and `README.md`.
4. Click **Commit changes**.
5. Copy your repository URL and submit it to PLP.

Example URL:
`https://github.com/YOUR-USERNAME/week-7-database-design-normalization`

Replace `YOUR-USERNAME` with your own GitHub username.
"""

(base / "answer.sql").write_text(sql, encoding="utf-8")
(base / "README.md").write_text(readme, encoding="utf-8")

zip_path = Path("/mnt/data/week-7-database-design-normalization.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(base / "answer.sql", arcname="week-7-database-design-normalization/answer.sql")
    z.write(base / "README.md", arcname="week-7-database-design-normalization/README.md")

print(f"Created {zip_path}")
print("Included: answer.sql, README.md")
