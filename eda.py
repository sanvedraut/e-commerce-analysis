import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv('ecommerce_cleaned.csv')

print("=== EXPLORATORY DATA ANALYSIS ===")

# 1. Monthly Sales Trend
monthly_sales = df.groupby('Month')['Revenue'].sum().reset_index()
print("\nMonthly Revenue:")
print(monthly_sales)

# Plot
monthly_sales['Month'] = monthly_sales['Month'].astype(str)
plt.figure(figsize=(12, 4))
plt.plot(monthly_sales['Month'], monthly_sales['Revenue'])
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('01_monthly_sales.png', dpi=300)
plt.close()

# 2. Top 10 Products by Quantity
print("\n\nTop 10 Products by Quantity Sold:")
top_products = df.groupby('Description')['Quantity'].sum().nlargest(10)
print(top_products)

plt.figure(figsize=(10, 6))
top_products.plot(kind='barh')
plt.title('Top 10 Products by Quantity')
plt.xlabel('Quantity Sold')
plt.tight_layout()
plt.savefig('02_top_products_qty.png', dpi=300)
plt.close()

# 3. Top 10 Products by Revenue
print("\n\nTop 10 Products by Revenue:")
top_revenue_products = df.groupby('Description')['Revenue'].sum().nlargest(10)
print(top_revenue_products)

plt.figure(figsize=(10, 6))
top_revenue_products.plot(kind='barh', color='green')
plt.title('Top 10 Products by Revenue')
plt.xlabel('Revenue ($)')
plt.tight_layout()
plt.savefig('03_top_products_revenue.png', dpi=300)
plt.close()

# 4. Top 10 Countries by Revenue
print("\n\nTop 10 Countries by Revenue:")
top_countries = df.groupby('Country')['Revenue'].sum().nlargest(10)
print(top_countries)

plt.figure(figsize=(10, 6))
top_countries.plot(kind='bar', color='orange')
plt.title('Top 10 Countries by Revenue')
plt.xlabel('Country')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('04_top_countries.png', dpi=300)
plt.close()

# 5. Customer Analysis
print("\n\nCustomer Statistics:")
customer_stats = df.groupby('CustomerID').agg({
    'InvoiceNo': 'count',
    'Revenue': 'sum',
    'Quantity': 'sum'
}).rename(columns={'InvoiceNo': 'Transactions'})

print(customer_stats.describe())

# Top customers
print("\nTop 10 Customers by Revenue:")
top_customers = customer_stats.nlargest(10, 'Revenue')
print(top_customers)

print("\nAll visualizations saved successfully!")
