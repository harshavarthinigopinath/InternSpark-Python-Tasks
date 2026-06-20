import pandas as pd

# 1. Our dataset
data = {
    'Product': ['Laptop', 'Mouse', 'Monitor', 'Laptop', 'Mouse', 'Monitor', 'Keyboard'],
    'Category': ['Electronics', 'Accessories', 'Electronics', 'Electronics', 'Accessories', 'Electronics', 'Accessories'],
    'Price': [1200, 25, 300, 1200, 25, 300, 50],
    'Quantity_Sold': [5, 20, 10, 4, 15, 8, 12]
}

df = pd.DataFrame(data)

print("--- 1. Original Dataset ---")
print(df)
print("\n" + "="*40 + "\n")

# 2. NEW: Calculate Total Revenue for each item (Price * Quantity)
df['Total_Revenue'] = df['Price'] * df['Quantity_Sold']

print("--- 2. Dataset with Total Revenue Column ---")
print(df)
print("\n" + "="*40 + "\n")

# 3. NEW: Group by Category to see total sales per category
category_summary = df.groupby('Category')['Total_Revenue'].sum().reset_index()

print("--- 3. Total Revenue by Category ---")
print(category_summary)