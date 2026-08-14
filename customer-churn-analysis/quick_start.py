import pandas as pd

# Load data
df = pd.read_csv('data/WA_Fn-UseC_-Telco-Customer-Churn.csv')

# Explore
print(f"Total Customers: {len(df)}")
print(f"Churn Rate: {(df['Churn']=='Yes').sum() / len(df):.2%}")
print(f"Features: {len(df.columns)}")

# Quick analysis
print("\nChurn by Contract:")
print(df.groupby('Contract')['Churn'].value_counts())

print("\nAvg Tenure - Churned vs Retained:")
print(df.groupby('Churn')['tenure'].mean())
