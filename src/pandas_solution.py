import os
import pandas as pd
from db_connection import get_connection


def run_pandas_solution(db_path: str, output_path: str):

    try:
        conn = get_connection(db_path)

        sales = pd.read_sql("SELECT * FROM Sales", conn)
        orders = pd.read_sql("SELECT * FROM Orders", conn)
        customers = pd.read_sql("SELECT * FROM Customer", conn)
        items = pd.read_sql("SELECT * FROM Items", conn)

       
        df = sales.merge(orders, on="order_id") \
                  .merge(customers, on="customer_id") \
                  .merge(items, on="item_id")

        
        df = df[(df["age"] >= 18) & (df["age"] <= 35)]

        
        df = df[df["quantity"].notna()]

        
        result = df.groupby(
            ["customer_id", "age", "item_name"],
            as_index=False
        )["quantity"].sum()

        
        result = result[result["quantity"] > 0]

        
        result["quantity"] = result["quantity"].astype(int)

        
        result.columns = ["Customer", "Age", "Item", "Quantity"]

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        result.to_csv(
            output_path,
            sep=";",
            index=False
        )

        conn.close()
        print("Pandas solution executed successfully.")

    except Exception as e:
        print(f"Pandas solution failed: {e}")
