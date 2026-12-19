# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 5
# Question No: 5.1

import pandas as pd

# Create sales dataset
data = {
    "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile", "Tablet"],
    "Category": ["Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Electronics"],
    "Quantity": [2, 3, 1, 4, 2, 3],
    "Price": [50000, 15000, 50000, 20000, 15000, 20000]
}

df = pd.DataFrame(data)

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("Original Sales Data:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Group sales by product
print("\nProduct-wise Sales:")
result = df.groupby("Product")["Total_Sales"].sum()
print(result)

# Calculate total revenue
print("\nTotal Revenue:", df["Total_Sales"].sum())

# Calculate average sales
print("Average Sales:", df["Total_Sales"].mean())

# Save cleaned data
df.to_csv("sales_report.csv", index=False)

print("\nSales report saved successfully!")