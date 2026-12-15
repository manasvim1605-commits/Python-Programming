
import pandas as pd

df = pd.read_csv(r"C:\Users\Manasvi M. Mandhare\Downloads\sales.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print("Total revenue: ", df["Revenue"].sum())
print("Total quantity sold: ", df["Quantity"].sum())
print("Average revenue per order: ", df["Revenue"].mean())
print("Highest order revenue: ", df["Revenue"].max())
print("Lowest order revenue: ", df["Revenue"].min())
print("Total orders: ", df["OrderID"].count())
