
import pandas as pd

# Reading CSV file
df = pd.read_csv(r"C:\Users\Manasvi M. Mandhare\Downloads\sales.csv")

# Creating Revenue column
df["Revenue"] = df["Quantity"] * df["Price"]

category_report = df.groupby("Category").agg(
    Total_ord=("OrderID", "count"),
    Total_qty=("Quantity", "sum"),
    Total_rev=("Revenue", "sum"),
    Avg_order_revenue=("Revenue", "mean"),
    Avg_unit_price=("Price", "mean")
)

print(category_report.round(2))
