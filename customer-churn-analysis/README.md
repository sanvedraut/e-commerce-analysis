# Customer Churn Prediction & Analysis

🎯 **Project 2: Customer Churn Prediction and Strategic Analysis**

This repository contains the code, analysis notebooks, interactive dashboard, and final report for predicting customer churn in a telecommunications dataset of 7,032 customers. 

## Project Overview
Telecom customer churn is a major bottleneck to profitability. This project utilizes Python (`pandas`, `matplotlib`, `seaborn`) to conduct Exploratory Data Analysis (EDA) and builds a `RandomForestClassifier` (`scikit-learn`) to identify at-risk customers, rank the key drivers of churn, and propose a customer retention playbook with estimated financial impact.

---

## Key Results & Insights

* **Baseline Metrics**: Cleaned dataset consists of **7,032 customers** with an overall churn rate of **26.58%**.
* **Contract Risk**: Month-to-month contracts have a **42.71%** churn rate. They constitute **94.8% of all churned accounts**.
* **Tenure Risk**: New customers are highly vulnerable; **47.68%** of customers in their first 12 months churn.
* **Service Risk**: Fiber Optic subscribers show a high churn rate of **41.89%** compared to DSL (**19.00%**).
* **Predictive Performance**: The Random Forest Classifier achieved **78.4% Accuracy**, with **62% Precision** and **48% Recall** for predicting churners.
* **Financial Recovery**: Target retention campaigns are projected to save **436 accounts**, recovering **$339,271/year** in annual revenue.

---

## Directory Structure

```
customer-churn-analysis/
├── README.md                           # Project documentation and guide
├── quick_start.py                      # Quick exploration script
├── requirements.txt                    # Project dependencies
├── data/
│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv # Official Kaggle Dataset
│   └── telco_churn.csv                 # Dataset copy
├── notebooks/
│   ├── 01_eda.ipynb                    # Data load and initial checks
│   ├── 02_analysis.ipynb               # Categorical groupings and EDA plots
│   └── 03_prediction_model.ipynb       # Random Forest training and evaluation
├── dashboards/
│   ├── dashboard.html                  # Premium Interactive HTML/CSS/JS Dashboard
│   └── dashboard_data.js               # Dynamic data for the dashboard
├── reports/
│   ├── churn_analysis_report.md        # Comprehensive executive summary report
│   └── images/                         # Visualizations for report
│       ├── churn_analysis.png
│       └── feature_importance.png
└── scripts/
    ├── download_data.py                # Dataset download helper script
    └── run_analysis.py                 # Full preprocessing, ML pipeline, and notebook creator
```

---

## Setup & Running the Code

### 1. Prerequisites
Ensure you have Python 3 installed. Clone this repository and navigate to the project directory:
```bash
cd customer-churn-analysis
```

### 2. Install Dependencies
Install the required Python packages:
```bash
pip install -r requirements.txt
```

### 3. Run download_data.py
Download the dataset from the repository (if not already downloaded):
```bash
python scripts/download_data.py
```

### 4. Run run_analysis.py
Execute the full preprocessing pipeline, model training, visualization, and programmatic notebook creation:
```bash
python scripts/run_analysis.py
```

### 5. Open the Dashboard
Open the interactive dashboard locally by opening the file in your preferred browser:
* Double-click on `dashboards/dashboard.html` or open it via terminal.
* Enjoy the glassmorphic styling, responsive KPIs, interactive Chart.js widgets, and risk tables.

---

## Resume Point Draft
**Customer Churn Prediction Analysis | Python, SQL, Statistical Analysis**
* Analyzed 7,032 customer records to identify churn patterns.
* Performed exploratory data analysis discovering:
  * **26.58%** overall churn rate with **39.86%** variation by contract type (Month-to-Month at 42.71% vs. Two-Year at 2.85%).
  * Month-to-month contracts show **15x** higher churn than two-year contracts.
  * Tenure is inversely correlated with churn (new customers < 12m exhibit **47.68%** churn).
* Built a predictive Random Forest Classifier identifying the top 5 churn factors: Total Charges, Monthly Charges, Tenure, Contract Type, and Payment Method.
* Generated actionable recommendations:
  * Focus retention on transitioning Month-to-Month customers to annual plans.
  * Target high-charge customers (especially Fiber Optic users at 41.89% churn).
  * Estimated **25%** churn reduction among high-risk segments, representing **436** saved accounts and **$339,271** in recovered annual revenue.
