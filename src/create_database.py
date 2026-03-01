import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_path = os.path.join(BASE_DIR, "data", "database.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()


cursor.executescript("""
DROP TABLE IF EXISTS Sales;
DROP TABLE IF EXISTS Orders;
DROP TABLE IF EXISTS Customer;
DROP TABLE IF EXISTS Items;
""")


cursor.executescript("""
CREATE TABLE Customer (
    customer_id INTEGER PRIMARY KEY,
    age INTEGER NOT NULL
);

CREATE TABLE Orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id)
);

CREATE TABLE Items (
    item_id INTEGER PRIMARY KEY,
    item_name TEXT NOT NULL
);

CREATE TABLE Sales (
    sale_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    item_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (item_id) REFERENCES Items(item_id)
);
""")


cursor.executemany(
    "INSERT INTO Items (item_id, item_name) VALUES (?, ?);",
    [
        (1, "x"),
        (2, "y"),
        (3, "z"),
    ],
)


cursor.executemany(
    "INSERT INTO Customer (customer_id, age) VALUES (?, ?);",
    [
        (1, 21),
        (2, 23),
        (3, 35),
        (4, 40)  
    ],
)


cursor.executemany(
    "INSERT INTO Orders (order_id, customer_id) VALUES (?, ?);",
    [
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 4)
    ],
)


cursor.executemany(
    "INSERT INTO Sales (order_id, item_id, quantity) VALUES (?, ?, ?);",
    [
        (1, 1, 5),
        (2, 1, 5),
        (3, 1, 1),
        (3, 2, 1),
        (3, 3, 1),
        (4, 3, 2),
        (5, 1, 10),  
        (1, 2, None),  
    ],
)

conn.commit()
conn.close()

print("Database created and populated successfully.")
