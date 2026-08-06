import pandas as pd

# Load data
df = pd.read_csv(r'C:\Users\rauts\Downloads\archive(4)\data.csv', encoding='ISO-8859-1')

# Explore
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(df.head())
print("\n--- Info ---")
print(df.info())
print("\n--- Describe ---")
print(df.describe())

# Quick analysis
print(f"\nTotal Revenue: ${(df['Quantity'] * df['UnitPrice']).sum():,.2f}")
print(f"Total Transactions: {df['InvoiceNo'].nunique()}")
print(f"Total Customers: {df['CustomerID'].nunique()}")
print(f"Countries: {df['Country'].nunique()}")
