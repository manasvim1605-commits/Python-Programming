
import pandas as pd

# Reading CSV file
df = pd.read_csv(r"C:\Users\Manasvi M. Mandhare\Downloads\sales.csv")

# Displaying dataset
print(df)
print(df.head())
print(df.tail())  # Display last 5 records

print(df.shape)  # Check number of rows and columns
print(df.info())  # Understand column datatypes and non-null values
print(df.describe())  # Statistical summary of dataset

# Unique categories
print(df["Category"].unique())

# Count occurrence of each unique category
print(df["Category"].value_counts())

# Filtering products based on price
exp_product = df[df["Price"] > 100]
print(exp_product)

# Filtering data based on multiple conditions
result = df[(df["Category"] == "Electronics") & (df["Price"] > 50)]
print(result)

# Sorting based on price
sorted_df = df.sort_values(by="Price", ascending=False)
print(sorted_df)

# Sorting based on multiple columns
sort_df = df.sort_values(
    by=["Category", "Price"],
    ascending=[True, False]
)
print(sort_df)

# Creating a new column based on price
df["Price_Category"] = df["Price"].apply(
    lambda x: "Premium" if x > 100
    else "Medium" if x >= 30
    else "Budget"
)

print(df)


# ---------------------------------------
# HANDLING MISSING VALUES AND DUPLICATES
# ---------------------------------------

data = {
    "Name": ["Rohan", "Harshita", "Chitra", "Rohan", "Ameya", "Chitra"],
    "Marks": [85, 75, 74, 85, 91, 74],
    "Attendance": [72, 56, None, 85, 72, None]
}

df2 = pd.DataFrame(data)

print(df2)

# Identifying missing values
print(df2.isnull())

# Counting missing values column-wise
print(df2.isnull().sum())

# Removing records containing missing values
clean_df = df2.dropna()
print(clean_df)

# Filling missing values with column mean
df2["Marks"] = df2["Marks"].fillna(df2["Marks"].mean())
df2["Attendance"] = df2["Attendance"].fillna(df2["Attendance"].mean())

print(df2)

# Identifying duplicate records
print(df2.duplicated())

# Removing duplicate records
df2 = df2.drop_duplicates()
print(df2)
