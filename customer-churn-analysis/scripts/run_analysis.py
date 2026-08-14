import os
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder

# Set style for charts
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.family'] = 'sans-serif'

# Define paths
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, 'data')
notebooks_dir = os.path.join(base_dir, 'notebooks')
dashboards_dir = os.path.join(base_dir, 'dashboards')
reports_dir = os.path.join(base_dir, 'reports')
images_dir = os.path.join(reports_dir, 'images')

os.makedirs(notebooks_dir, exist_ok=True)
os.makedirs(dashboards_dir, exist_ok=True)
os.makedirs(reports_dir, exist_ok=True)
os.makedirs(images_dir, exist_ok=True)

csv_path = os.path.join(data_dir, 'WA_Fn-UseC_-Telco-Customer-Churn.csv')
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"Dataset not found at {csv_path}. Please run download_data.py first.")

# 1. Load Data
df_raw = pd.read_csv(csv_path)
print(f"Loaded {len(df_raw)} records with {len(df_raw.columns)} columns.")

# 2. Data Cleaning & Prep
df = df_raw.copy()
df = df.drop(['customerID'], axis=1)

# Convert TotalCharges to numeric (empty strings convert to NaN)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
missing_total_charges = df['TotalCharges'].isnull().sum()
print(f"Missing TotalCharges values: {missing_total_charges}")
df = df.dropna()
print(f"After dropping NaNs: {len(df)} records.")

# Save binary churn target before encoding other variables
df['Churn_Binary'] = (df['Churn'] == 'Yes').astype(int)

# Create age groups/tenure groups/monthly charges groups for EDA
df['TenureGroup'] = pd.cut(df['tenure'], bins=[0, 12, 24, 48, 72], labels=['0-12m', '12-24m', '24-48m', '48-72m'])
df['ChargeGroup'] = pd.qcut(df['MonthlyCharges'], q=5, labels=['Very Low', 'Low', 'Medium', 'High', 'Very High'])

# Let's perform EDA before encoding categorical variables for model training
churn_rate = df['Churn_Binary'].mean()
print(f"Overall Churn Rate: {churn_rate:.2%}")

# EDA 1: Churn by Contract
contract_churn = df.groupby('Contract')['Churn_Binary'].agg(['count', 'sum', 'mean']).reset_index()
contract_churn.columns = ['Contract', 'Total', 'Churned', 'ChurnRate']
print("\nChurn by Contract:")
print(contract_churn)

# EDA 2: Churn by Internet Service
internet_churn = df.groupby('InternetService')['Churn_Binary'].agg(['count', 'sum', 'mean']).reset_index()
internet_churn.columns = ['InternetService', 'Total', 'Churned', 'ChurnRate']
print("\nChurn by Internet Service:")
print(internet_churn)

# EDA 3: Churn by Tenure Group
tenure_churn = df.groupby('TenureGroup', observed=False)['Churn_Binary'].agg(['count', 'sum', 'mean']).reset_index()
tenure_churn.columns = ['TenureGroup', 'Total', 'Churned', 'ChurnRate']
print("\nChurn by Tenure:")
print(tenure_churn)

# EDA 4: Churn by Monthly Charges Group
charge_churn = df.groupby('ChargeGroup', observed=False)['Churn_Binary'].agg(['count', 'sum', 'mean']).reset_index()
charge_churn.columns = ['ChargeGroup', 'Total', 'Churned', 'ChurnRate']
print("\nChurn by Monthly Charges:")
print(charge_churn)

# 3. Visualizations
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Contract Type Churn Rate
sns.barplot(x='Contract', y='ChurnRate', data=contract_churn, ax=axes[0, 0], palette='viridis')
axes[0, 0].set_title('Churn Rate by Contract Type', fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Churn Rate')
axes[0, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: '{:.0%}'.format(y)))

# Tenure Group Churn Rate
sns.barplot(x='TenureGroup', y='ChurnRate', data=tenure_churn, ax=axes[0, 1], palette='plasma')
axes[0, 1].set_title('Churn Rate by Tenure Group', fontsize=14, fontweight='bold')
axes[0, 1].set_ylabel('Churn Rate')
axes[0, 1].yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: '{:.0%}'.format(y)))

# Monthly Charges Churn Rate
sns.barplot(x='ChargeGroup', y='ChurnRate', data=charge_churn, ax=axes[1, 0], palette='magma')
axes[1, 0].set_title('Churn Rate by Monthly Charges Quantiles', fontsize=14, fontweight='bold')
axes[1, 0].set_ylabel('Churn Rate')
axes[1, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: '{:.0%}'.format(y)))

# Internet Service Churn Rate
sns.barplot(x='InternetService', y='ChurnRate', data=internet_churn, ax=axes[1, 1], palette='coolwarm')
axes[1, 1].set_title('Churn Rate by Internet Service Type', fontsize=14, fontweight='bold')
axes[1, 1].set_ylabel('Churn Rate')
axes[1, 1].yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: '{:.0%}'.format(y)))

plt.tight_layout()
plt.savefig(os.path.join(images_dir, 'churn_analysis.png'), dpi=150)
plt.close()

# 4. Prepare data for model training
# We encode categorical columns. Keep track of column names
df_model = df.copy()
# Drop temporary EDA columns and Churn (we have Churn_Binary as target)
df_model = df_model.drop(['Churn', 'TenureGroup', 'ChargeGroup'], axis=1)

# Encode categorical columns
le_dict = {}
categorical_cols = df_model.select_dtypes(include='object').columns
for col in categorical_cols:
    le = LabelEncoder()
    df_model[col] = le.fit_transform(df_model[col])
    le_dict[col] = le

# Rename Churn_Binary back to Churn for model target
df_model = df_model.rename(columns={'Churn_Binary': 'Churn'})

# Split data
X = df_model.drop('Churn', axis=1)
y = df_model['Churn']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Feature Importance
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': rf.feature_importances_
}).sort_values('Importance', ascending=False)

print("\nTop 10 Churn Factors:")
print(feature_importance.head(10))

# Visualize Feature Importance
plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=feature_importance.head(10), palette='viridis')
plt.title('Top 10 Features Influencing Churn (Random Forest)', fontsize=14, fontweight='bold')
plt.xlabel('Importance Score')
plt.ylabel('Feature')
plt.tight_layout()
plt.savefig(os.path.join(images_dir, 'feature_importance.png'), dpi=150)
plt.close()

# Model Performance
y_pred = rf.predict(X_test)
y_pred_proba = rf.predict_proba(X_test)[:, 1]

report = classification_report(y_test, y_pred, output_dict=True)
cm = confusion_matrix(y_test, y_pred).tolist()

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Identify at-risk customers in the full dataset
# Run prediction on the entire preprocessed dataset
all_pred_proba = rf.predict_proba(X)[:, 1]
df['Churn_Probability'] = all_pred_proba

# High-risk segment: churn probability > 50%
high_risk_df = df[df['Churn_Probability'] > 0.5].sort_values('Churn_Probability', ascending=False)
at_risk_count = len(high_risk_df)
print(f"\nAt-Risk Customers (Probability > 50%): {at_risk_count} (out of {len(df)})")

# Let's extract some high-risk profiles for the dashboard
high_risk_sample = high_risk_df[['gender', 'Contract', 'MonthlyCharges', 'tenure', 'InternetService', 'Churn_Probability']].head(10).to_dict(orient='records')

# Calculate retention stats
# Estimate that we can prevent 25% of churn if retention actions are implemented
expected_reduction = 0.25
estimated_saved_customers = int(at_risk_count * expected_reduction)
average_monthly_charge = df['MonthlyCharges'].mean()
estimated_monthly_savings = estimated_saved_customers * average_monthly_charge
estimated_annual_savings = estimated_monthly_savings * 12

# Create the data payload for the dashboard
dashboard_data = {
    "kpis": {
        "total_customers": len(df),
        "churn_rate": float(churn_rate),
        "at_risk_customers": int(at_risk_count),
        "retention_rate": float(1 - churn_rate),
        "estimated_churn_reduction_pct": expected_reduction,
        "estimated_saved_customers": estimated_saved_customers,
        "estimated_annual_savings": float(estimated_annual_savings)
    },
    "contract_churn": contract_churn.to_dict(orient='records'),
    "internet_churn": internet_churn.to_dict(orient='records'),
    "tenure_churn": tenure_churn.to_dict(orient='records'),
    "charge_churn": charge_churn.to_dict(orient='records'),
    "feature_importance": feature_importance.head(10).to_dict(orient='records'),
    "confusion_matrix": cm,
    "model_metrics": {
        "accuracy": float(report['accuracy']),
        "precision_churn": float(report['1.0']['precision'] if '1.0' in report else report['1']['precision']),
        "recall_churn": float(report['1.0']['recall'] if '1.0' in report else report['1']['recall']),
        "f1_churn": float(report['1.0']['f1-score'] if '1.0' in report else report['1']['f1-score']),
        "precision_retained": float(report['0.0']['precision'] if '0.0' in report else report['0']['precision']),
        "recall_retained": float(report['0.0']['recall'] if '0.0' in report else report['0']['recall'])
    },
    "high_risk_profiles": high_risk_sample
}

# Write JS data file for dashboard
js_content = f"const dashboardData = {json.dumps(dashboard_data, indent=2)};"
with open(os.path.join(dashboards_dir, 'dashboard_data.js'), 'w') as f:
    f.write(js_content)
print(f"Saved dashboard data to {os.path.join(dashboards_dir, 'dashboard_data.js')}")


# --- PROGRAMMATIC JUPYTER NOTEBOOK CREATION ---
def create_notebook(filename, cells):
    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3 (ipykernel)",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    filepath = os.path.join(notebooks_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f"Generated notebook {filepath}")

# Notebook 1: EDA
cells_eda = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Project 2: Customer Churn - 01 Exploratory Data Analysis\n",
            "This notebook loads the Telco Customer Churn dataset and explores its dimensions, target distribution, and baseline statistics."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import pandas as pd\n",
            "import numpy as np\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "\n",
            "%matplotlib inline\n",
            "sns.set_theme(style=\"whitegrid\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 1. Load Data"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Load the dataset\n",
            "df = pd.read_csv('../data/WA_Fn-UseC_-Telco-Customer-Churn.csv')\n",
            "print(\"Shape:\", df.shape)\n",
            "df.head()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2. Basic Dataset Info"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "df.info()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3. Check Target (Churn) Distribution"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "print(df['Churn'].value_counts())\n",
            "print(\"\\nChurn Percentages:\")\n",
            "print(df['Churn'].value_counts(normalize=True))"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4. Initial Insights"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "print(\"Churn by Contract Type:\")\n",
            "print(df.groupby('Contract')['Churn'].value_counts(normalize=True))\n",
            "\n",
            "print(\"\\nAvg Tenure - Churned vs Retained:\")\n",
            "print(df.groupby('Churn')['tenure'].mean())"
        ]
    }
]
create_notebook('01_eda.ipynb', cells_eda)

# Notebook 2: Analysis (Cleaning & In-depth EDA)
cells_analysis = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Project 2: Customer Churn - 02 Data Cleaning & In-Depth Analysis\n",
            "This notebook prepares the data (handles datatypes, drops identifiers, encodes categorical variables) and performs structured grouping to identify patterns in contract types, charges, tenure, and services."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import pandas as pd\n",
            "import numpy as np\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "from sklearn.preprocessing import LabelEncoder\n",
            "\n",
            "%matplotlib inline\n",
            "sns.set_theme(style=\"whitegrid\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 1. Load Data and Clean"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "df = pd.read_csv('../data/WA_Fn-UseC_-Telco-Customer-Churn.csv')\n",
            "df = df.drop(['customerID'], axis=1)\n",
            "\n",
            "# Fix TotalCharges datatype\n",
            "df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')\n",
            "print(\"NaNs in TotalCharges:\", df['TotalCharges'].isnull().sum())\n",
            "df = df.dropna()\n",
            "print(\"Final cleaned shape:\", df.shape)"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2. Convert Target and Encode Variables"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "df['Churn_Binary'] = (df['Churn'] == 'Yes').astype(int)\n",
            "\n",
            "# Grouping variables for EDA\n",
            "df['TenureGroup'] = pd.cut(df['tenure'], bins=[0, 12, 24, 48, 72], labels=['0-12m', '12-24m', '24-48m', '48-72m'])\n",
            "df['ChargeGroup'] = pd.qcut(df['MonthlyCharges'], q=5, labels=['Very Low', 'Low', 'Medium', 'High', 'Very High'])\n",
            "\n",
            "print(\"Data cleaning and grouping completed.\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3. In-Depth Group Analysis"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Contract Churn\n",
            "print(df.groupby('Contract')['Churn_Binary'].agg(['count', 'sum', 'mean']))\n",
            "\n",
            "# Internet Service Churn\n",
            "print(df.groupby('InternetService')['Churn_Binary'].agg(['count', 'sum', 'mean']))\n",
            "\n",
            "# Tenure Churn\n",
            "print(df.groupby('TenureGroup', observed=False)['Churn_Binary'].agg(['count', 'sum', 'mean']))"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4. Visualizations"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "fig, axes = plt.subplots(2, 2, figsize=(14, 10))\n",
            "\n",
            "sns.barplot(x='Contract', y='Churn_Binary', data=df, ax=axes[0, 0], ci=None, palette='viridis')\n",
            "axes[0, 0].set_title('Churn Rate by Contract Type')\n",
            "axes[0, 0].set_ylabel('Churn Rate')\n",
            "\n",
            "sns.barplot(x='TenureGroup', y='Churn_Binary', data=df, ax=axes[0, 1], ci=None, palette='plasma')\n",
            "axes[0, 1].set_title('Churn Rate by Tenure Group')\n",
            "axes[0, 1].set_ylabel('Churn Rate')\n",
            "\n",
            "sns.barplot(x='ChargeGroup', y='Churn_Binary', data=df, ax=axes[1, 0], ci=None, palette='magma')\n",
            "axes[1, 0].set_title('Churn Rate by Monthly Charges Quantiles')\n",
            "axes[1, 0].set_ylabel('Churn Rate')\n",
            "\n",
            "sns.barplot(x='InternetService', y='Churn_Binary', data=df, ax=axes[1, 1], ci=None, palette='coolwarm')\n",
            "axes[1, 1].set_title('Churn Rate by Internet Service Type')\n",
            "axes[1, 1].set_ylabel('Churn Rate')\n",
            "\n",
            "plt.tight_layout()\n",
            "plt.show()"
        ]
    }
]
create_notebook('02_analysis.ipynb', cells_analysis)

# Notebook 3: Prediction Model
cells_prediction = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Project 2: Customer Churn - 03 Predictive Model\n",
            "This notebook builds a Random Forest model to predict customer churn, evaluates performance on a test set, and analyzes feature importances."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import pandas as pd\n",
            "import numpy as np\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "from sklearn.model_selection import train_test_split\n",
            "from sklearn.ensemble import RandomForestClassifier\n",
            "from sklearn.metrics import classification_report, confusion_matrix\n",
            "from sklearn.preprocessing import LabelEncoder\n",
            "\n",
            "%matplotlib inline\n",
            "sns.set_theme(style=\"whitegrid\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 1. Load Preprocessing Pipeline"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "df = pd.read_csv('../data/WA_Fn-UseC_-Telco-Customer-Churn.csv')\n",
            "df = df.drop(['customerID'], axis=1)\n",
            "df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')\n",
            "df = df.dropna()\n",
            "\n",
            "# Encode categorical variables\n",
            "le_dict = {}\n",
            "for col in df.select_dtypes(include='object').columns:\n",
            "    if col != 'Churn':\n",
            "        le = LabelEncoder()\n",
            "        df[col] = le.fit_transform(df[col])\n",
            "        le_dict[col] = le\n",
            "\n",
            "df['Churn'] = (df['Churn'] == 'Yes').astype(int)\n",
            "df.head()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2. Train-Test Split"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "X = df.drop('Churn', axis=1)\n",
            "y = df['Churn']\n",
            "\n",
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)\n",
            "print(f\"Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3. Train Random Forest Classifier"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "rf = RandomForestClassifier(n_estimators=100, random_state=42)\n",
            "rf.fit(X_train, y_train)\n",
            "print(\"Model training completed.\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4. Model Evaluation"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "y_pred = rf.predict(X_test)\n",
            "print(\"Classification Report:\\n\")\n",
            "print(classification_report(y_test, y_pred))\n",
            "\n",
            "print(\"Confusion Matrix:\\n\")\n",
            "cm = confusion_matrix(y_test, y_pred)\n",
            "sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Retained', 'Churned'], yticklabels=['Retained', 'Churned'])\n",
            "plt.ylabel('Actual')\n",
            "plt.xlabel('Predicted')\n",
            "plt.title('Confusion Matrix')\n",
            "plt.show()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 5. Feature Importance"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "feature_importance = pd.DataFrame({\n",
            "    'Feature': X.columns,\n",
            "    'Importance': rf.feature_importances_\n",
            "}).sort_values('Importance', ascending=False)\n",
            "\n",
            "sns.barplot(x='Importance', y='Feature', data=feature_importance.head(10), palette='viridis')\n",
            "plt.title('Top 10 Features Influencing Churn')\n",
            "plt.show()"
        ]
    }
]
create_notebook('03_prediction_model.ipynb', cells_prediction)

print("Pipeline executed and all notebooks generated successfully!")
