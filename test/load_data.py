import pandas as pd
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("ecommerce.db")

customers = pd.read_csv(r"C:\Users\Kusha\Downloads\Ecommerce Order Dataset\test\df_Customers.csv")
order_items = pd.read_csv(r"C:\Users\Kusha\Downloads\Ecommerce Order Dataset\test\df_OrderItems.csv")
orders = pd.read_csv(r"C:\Users\Kusha\Downloads\Ecommerce Order Dataset\test\df_Orders.csv")
payments = pd.read_csv(r"C:\Users\Kusha\Downloads\Ecommerce Order Dataset\test\df_Payments.csv")
products = pd.read_csv(r"C:\Users\Kusha\Downloads\Ecommerce Order Dataset\test\df_Products.csv")


customers.to_sql("customers", conn, if_exists="replace", index=False)
order_items.to_sql("order_items", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
payments.to_sql("payments", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)

conn.close()

print("✅ All CSV files loaded into ecommerce.db")

import sqlite3

# Step 1: Connect to your SQLite DB
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# Step 2: Read queries from queries.sql
with open(r"c:\Users\Kusha\Downloads\Ecommerce Order Dataset\test\queries.sql", "r") as f:
    sql_script = f.read()

# Step 3: Split queries by semicolon (ignores empty lines)
queries = [q.strip() for q in sql_script.split(";") if q.strip()]

# Step 4: Run each query
for i, query in enumerate(queries, start=1):
    print(f"\n🔹 Query {i}: {query}\n")
    try:
        cursor.execute(query)
        results = cursor.fetchall()

        # Print results in a readable way
        for row in results:
            print(row)

    except Exception as e:
        print(f"⚠️ Error: {e}")

# Step 5: Close connection
conn.close()

import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

tables = ["customers", "order_items", "orders", "payments", "products"]

for table in tables:
    df = pd.read_sql_query(f"SELECT * FROM {table}", conn)
    df.to_csv(f"{table}.csv", index=False)

conn.close()

