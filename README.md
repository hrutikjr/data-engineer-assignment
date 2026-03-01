# Eastvantage Data Engineer Assignment

## Overview
This project provides two solutions to extract total quantities of items purchased by customers aged 18–35 from a SQLite database.

Solutions:
1. Pure SQL aggregation
2. Pandas-based aggregation

Both solutions generate identical CSV outputs.

---

## Setup Instructions

1. Clone repository
2. Install dependencies

pip install -r requirements.txt

3. Place provided SQLite database file inside:

data/database.db

---

## How to Run

python src/main.py

Outputs will be generated in the output/ directory:

- output_sql.csv
- output_pandas.csv

---

## Output Format

Customer;Age;Item;Quantity

- Semicolon delimiter
- No decimal quantities
- Items with total quantity = 0 are excluded
- NULL quantities are ignored

---

## Assumptions

- Quantity column is stored as integer
- NULL means not purchased
- Age filter is inclusive (18–35)
- Database schema matches ER diagram provided

---

## Error Handling

- Database connection wrapped in try/except
- File writing handled safely
- Scripts fail gracefully with descriptive errors
