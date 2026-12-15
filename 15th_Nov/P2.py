import pandas as pd

# Reading CSV file
df = pd.read_csv(r"C:\Users\Manasvi M. Mandhare\Downloads\sales.csv")
category_qty=df.groupby("Category")["Quantity"].sum()
print(category_qty)