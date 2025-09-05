import sqlite3
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor

# ------------------------
# 1️⃣ Load & prepare data
# ------------------------
conn = sqlite3.connect("ecommerce.db")

query = """
SELECT 
    o.order_id,
    COUNT(oi.product_id) AS total_products,
    SUM(oi.price + oi.shipping_charges) AS order_value,
    COUNT(p.payment_type) AS payment_methods
FROM orders o
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN payments p ON o.order_id = p.order_id
GROUP BY o.order_id;
"""

df = pd.read_sql_query(query, conn)

# Also export "orders" table to CSV (for Power BI import)
orders_df = pd.read_sql("SELECT * FROM orders", conn)
orders_df.to_csv("orders.csv", index=False)

conn.close()

print("✅ Sample Data:")
print(df.head())

# ------------------------
# 2️⃣ Train model
# ------------------------
X = df[["total_products", "payment_methods"]]   # predictors
y = df["order_value"]                           # target (numeric revenue)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# ------------------------
# 3️⃣ Evaluate model
# ------------------------
y_pred = model.predict(X_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\n📊 Model Evaluation:")
print(f"RMSE (Root Mean Square Error): {rmse:.2f}")
print(f"R² Score: {r2:.2f}")

# ------------------------
# 4️⃣ Make prediction
# ------------------------
sample = pd.DataFrame({
    "total_products": [3],
    "payment_methods": [1]
})
predicted_value = model.predict(sample)[0]

print(f"\n💰 Predicted Revenue for sample order: {predicted_value:.2f}")
