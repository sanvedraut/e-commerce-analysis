import pandas as pd
import numpy as np

# Reload data
df = pd.read_csv(r'C:\Users\rauts\Downloads\archive(4)\data.csv', encoding='ISO-8859-1')

print("=== DATA CLEANING ===")

# 1. Remove cancellations (negative quantities)
print(f"Before: {len(df)} rows")
df = df[df['Quantity'] > 0]
print(f"After removing cancellations: {len(df)} rows")

# 2. Remove missing CustomerID (important for analysis)
df = df.dropna(subset=['CustomerID'])
print(f"After removing missing CustomerID: {len(df)} rows")

# 3. Remove bad prices
df = df[df['UnitPrice'] > 0]
print(f"After removing bad prices: {len(df)} rows")

# 4. Create Revenue column (IMPORTANT)
df['Revenue'] = df['Quantity'] * df['UnitPrice']
print(f"\nRevenue column created")
print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")

# 5. Convert date to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Month'] = df['InvoiceDate'].dt.to_period('M')
df['Day'] = df['InvoiceDate'].dt.day_name()
df['Hour'] = df['InvoiceDate'].dt.hour
df['Quarter'] = df['InvoiceDate'].dt.quarter

print(f"\nDate columns created:")
print(f"Date range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")

# 6. Save cleaned data
df.to_csv('ecommerce_cleaned.csv', index=False)
print("\nCleaned data saved to 'ecommerce_cleaned.csv'")

# Summary
print("\n=== CLEANED DATA SUMMARY ===")
print(f"Total rows: {len(df)}")
print(f"Total revenue: ${df['Revenue'].sum():,.2f}")
print(f"Avg transaction value: ${df.groupby('InvoiceNo')['Revenue'].sum().mean():,.2f}")
print(f"Total customers: {df['CustomerID'].nunique()}")
print(f"Total products: {df['StockCode'].nunique()}")
print(f"Countries: {df['Country'].nunique()}")
