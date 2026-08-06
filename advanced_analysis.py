import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Load cleaned data
df = pd.read_csv('ecommerce_cleaned.csv')
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

print("=== STARTING ADVANCED ANALYSIS ===")

# ==============================================================================
# 1. RFM SEGMENTATION
# ==============================================================================
print("\n1. Calculating RFM Metrics...")

# Reference date is max invoice date + 1 day
ref_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)

# Group by customer
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (ref_date - x.max()).days, # Recency
    'InvoiceNo': 'nunique',                             # Frequency
    'Revenue': 'sum'                                    # Monetary
}).rename(columns={
    'InvoiceDate': 'Recency',
    'InvoiceNo': 'Frequency',
    'Revenue': 'Monetary'
})

# Filter out zero monetary values if any
rfm = rfm[rfm['Monetary'] > 0]

# Score R, F, M using quintiles
# Recency: lower is better -> labels 5 to 1 (5 is most recent)
rfm['R_Score'] = pd.qcut(rfm['Recency'], q=5, labels=[5, 4, 3, 2, 1])

# Frequency: higher is better -> labels 1 to 5.
# Frequency might have duplicate bin edges due to many low frequency customers. We use rank method to resolve.
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), q=5, labels=[1, 2, 3, 4, 5])

# Monetary: higher is better -> labels 1 to 5
rfm['M_Score'] = pd.qcut(rfm['Monetary'], q=5, labels=[1, 2, 3, 4, 5])

# Combine scores
rfm['RFM_Segment'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
rfm['RFM_Score'] = rfm[['R_Score', 'F_Score', 'M_Score']].sum(axis=1)

# Define segmentation logic
def segment_customer(row):
    r = int(row['R_Score'])
    f = int(row['F_Score'])
    m = int(row['M_Score'])
    
    # Segment definitions based on standard RFM maps
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'
    elif r >= 3 and f >= 3 and m >= 3:
        return 'Loyal Customers'
    elif r >= 3 and f >= 1 and m >= 3:
        return 'Potential Loyalists'
    elif r >= 4 and f == 1:
        return 'Recent Customers'
    elif r >= 3 and f == 1:
        return 'Promising'
    elif r <= 2 and f >= 4 and m >= 4:
        return 'Cant Lose Them'
    elif r <= 3 and f <= 2 and m <= 2:
        return 'Hibernating'
    elif r <= 2 and m >= 3:
        return 'At Risk'
    else:
        return 'Need Attention'

rfm['Segment'] = rfm.apply(segment_customer, axis=1)

print("\nRFM Segment distribution:")
print(rfm['Segment'].value_counts())

# Save RFM data
rfm.to_csv('rfm_segments.csv')
print("Saved 'rfm_segments.csv'")

# Plot RFM distribution
plt.figure(figsize=(10, 6))
sns.countplot(y='Segment', data=rfm, order=rfm['Segment'].value_counts().index, palette='viridis')
plt.title('Customer Segments by RFM Analysis')
plt.xlabel('Number of Customers')
plt.ylabel('Segment')
plt.tight_layout()
plt.savefig('05_rfm_segments.png', dpi=300)
plt.close()


# ==============================================================================
# 2. COHORT RETENTION ANALYSIS
# ==============================================================================
print("\n2. Performing Cohort Retention Analysis...")

# Define transaction month
df['TxMonth'] = df['InvoiceDate'].dt.to_period('M')

# Find first transaction month for each customer
df['CohortMonth'] = df.groupby('CustomerID')['InvoiceDate'].transform('min').dt.to_period('M')

# Calculate cohort index (months since first purchase)
df['CohortIndex'] = (df['TxMonth'].dt.year - df['CohortMonth'].dt.year) * 12 + (df['TxMonth'].dt.month - df['CohortMonth'].dt.month)

# Group by CohortMonth and CohortIndex
cohort_data = df.groupby(['CohortMonth', 'CohortIndex'])['CustomerID'].nunique().reset_index()

# Pivot to cohort matrix
cohort_matrix = cohort_data.pivot(index='CohortMonth', columns='CohortIndex', values='CustomerID')

# Calculate retention rate
cohort_sizes = cohort_matrix.iloc[:, 0]
retention_matrix = cohort_matrix.divide(cohort_sizes, axis=0)

# Format index
retention_matrix.index = retention_matrix.index.astype(str)

# Save cohorts data
retention_matrix.to_csv('cohort_retention.csv')
print("Saved 'cohort_retention.csv'")

# Plot cohort heatmap
plt.figure(figsize=(14, 8))
sns.heatmap(retention_matrix, annot=True, fmt='.1%', cmap='YlGnBu', vmin=0.0, vmax=0.5, cbar=True)
plt.title('Cohort Retention Analysis (Percentage of Active Customers)')
plt.xlabel('Cohort Index (Months)')
plt.ylabel('Cohort Month')
plt.tight_layout()
plt.savefig('06_cohort_retention.png', dpi=300)
plt.close()


# ==============================================================================
# 3. PREPARING DATA FOR TABLEAU
# ==============================================================================
print("\n3. Generating Tableau Dashboard Views...")

# View 1: Customer segmentation mapping
tableau_rfm = rfm.reset_index()[['CustomerID', 'Recency', 'Frequency', 'Monetary', 'RFM_Score', 'Segment']]
tableau_rfm.to_csv('tableau_rfm.csv', index=False)

# View 2: Monthly cohort retention mapping (flattened)
tableau_cohorts = cohort_data.copy()
tableau_cohorts['CohortSize'] = tableau_cohorts['CohortMonth'].map(cohort_sizes)
tableau_cohorts['RetentionRate'] = tableau_cohorts['CustomerID'] / tableau_cohorts['CohortSize']
tableau_cohorts['CohortMonth'] = tableau_cohorts['CohortMonth'].astype(str)
tableau_cohorts.rename(columns={'CustomerID': 'ActiveCustomers'}, inplace=True)
tableau_cohorts.to_csv('tableau_cohorts.csv', index=False)

# View 3: Daily Sales mapping (time-series)
tableau_daily_sales = df.groupby(['InvoiceDate', 'Country']).agg({
    'Revenue': 'sum',
    'Quantity': 'sum',
    'InvoiceNo': 'nunique',
    'CustomerID': 'nunique'
}).reset_index().rename(columns={'InvoiceNo': 'Transactions', 'CustomerID': 'Customers'})
tableau_daily_sales.to_csv('tableau_daily_sales.csv', index=False)

# View 4: Product Performance
tableau_product_perf = df.groupby(['StockCode', 'Description', 'Country']).agg({
    'Revenue': 'sum',
    'Quantity': 'sum',
    'InvoiceNo': 'nunique'
}).reset_index().rename(columns={'InvoiceNo': 'Transactions'})
tableau_product_perf.to_csv('tableau_product_perf.csv', index=False)

print("Generated all Tableau CSV exports successfully:")
print("- 'tableau_rfm.csv'")
print("- 'tableau_cohorts.csv'")
print("- 'tableau_daily_sales.csv'")
print("- 'tableau_product_perf.csv'")

print("\nAll advanced analysis completed successfully!")
