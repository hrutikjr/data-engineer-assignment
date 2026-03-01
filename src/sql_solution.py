import os
import csv
from db_connection import get_connection


def run_sql_solution(db_path: str, output_path: str):
    

    query = """
        SELECT 
            c.customer_id AS Customer,
            c.age AS Age,
            i.item_name AS Item,
            SUM(s.quantity) AS Quantity
        FROM Sales s
        JOIN Orders o ON s.order_id = o.order_id
        JOIN Customer c ON o.customer_id = c.customer_id
        JOIN Items i ON s.item_id = i.item_id
        WHERE 
            c.age BETWEEN 18 AND 35
            AND s.quantity IS NOT NULL
        GROUP BY 
            c.customer_id, c.age, i.item_name
        HAVING 
            SUM(s.quantity) > 0
        ORDER BY 
            c.customer_id;
    """

    try:
        conn = get_connection(db_path)
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["Customer", "Age", "Item", "Quantity"])

            for row in rows:
                
                formatted_row = [
                    row[0],
                    row[1],
                    row[2],
                    int(row[3])
                ]
                writer.writerow(formatted_row)

        conn.close()
        print("SQL solution executed successfully.")

    except Exception as e:
        print(f"SQL solution failed: {e}")
