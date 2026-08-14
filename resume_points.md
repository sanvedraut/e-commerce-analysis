# Project 1 Resume Statements & Metrics

This file holds your resume talking points, metrics, and project findings so you can easily reference them later when editing your CV or portfolio.

---

## 💼 Resume Statements

*   **E-Commerce Sales Analytics & Customer Segmentation Dashboard | Python, SQL, Tableau, LaTeX**
    *   Designed and built an end-to-end data pipeline to analyze **397,884 transaction records** (cleaned and preprocessed from 541K+ raw entries).
    *   Analyzed revenue seasonality trends, revealing a **131% sales uplift during Q4** peaking at **$1.16M in November 2011**.
    *   Conducted **RFM (Recency, Frequency, Monetary) Analysis** to segment a base of **4,338 active customers** into actionable cohorts: 962 Champions, 758 Loyal Customers, 949 Hibernating, and 529 At Risk.
    *   Performed **Monthly Cohort Retention Analysis** in Python, establishing that the December 2010 customer cohort maintained a high **35-50% retention rate** over a 12-month period.
    *   Engineered **4 clean, flat database views** and built an interactive web dashboard (HTML5/CSS/Chart.js) and a Tableau Dashboard with 6+ charts to visualize business KPIs.
    *   Identified that the **United Kingdom** represents **82% ($7.30M)** of the total **$8.91M revenue**, and derived strategic targeting recommendations for secondary markets (Netherlands, EIRE, Germany).

---

## 📊 Key Findings & Metrics
- **Total Revenue:** $8,911,407.90
- **AOV (Average Order Value):** $480.87
- **Active Customers:** 4,338
- **Total Products:** 3,665
- **Regions/Countries:** 37
- **Seasonality Peak:** Q4 (November 2011 peaked at $1,161,817.38)
- **High-Value Segment:** Champions (962) and Loyal Customers (758) make up ~40% of the active base.
- **Top Product:** `PAPER CRAFT, LITTLE BIRDIE` (Quantity: 80,995, Revenue: $168,469.60)
- **Cleaning Filter Details:**
  - Raw: 541,909 rows
  - Cancellations removed: -10,624
  - Missing CustomerIDs removed: -133,361
  - Negative/zero UnitPrices removed: -40
  - Cleaned: 397,884 rows

---

# Project 2 Resume Statements & Metrics

This section holds your resume talking points, metrics, and project findings for the customer churn prediction analysis.

---

## 💼 Resume Statements

*   **Customer Churn Prediction Analysis | Python, SQL, Statistical Analysis**
    *   Analyzed **7,032 customer records** to identify churn patterns and customer demographics.
    *   Performed exploratory data analysis discovering:
        *   **26.58%** overall churn rate with **39.86%** variation by contract type (Month-to-Month at 42.71% vs. Two-Year at 2.85%).
        *   Month-to-month contracts show **15x** higher churn rate than two-year contracts, accounting for **94.8% of all churned accounts**.
        *   Tenure is inversely correlated with churn (new customers in their first 12 months exhibit a high **47.68%** churn rate).
    *   Built a predictive **Random Forest Classifier** achieving **78.4% accuracy** to identify the top 5 churn factors: Total Charges, Monthly Charges, Tenure, Contract Type, and Payment Method.
    *   Generated actionable recommendations:
        *   Transition high-risk month-to-month subscribers to annual plans.
        *   Target technical check-ups for high-charge Fiber Optic users (41.89% churn).
        *   Estimated **25%** churn reduction among high-risk segments, representing **436** saved accounts and **$339,271** in recovered annual revenue.

---

## 📊 Key Findings & Metrics
- **Total Customer Accounts:** 7,032 (after removing 11 rows missing `TotalCharges`)
- **Overall Churn Rate:** 26.58% (1,869 churned)
- **At-Risk Segment:** 1,746 customers with model churn probability > 50%
- **Churn by Contract Type:**
  - Month-to-month: 42.71% (1,655 out of 3,875)
  - One year: 11.28% (166 out of 1,472)
  - Two year: 2.85% (48 out of 1,685)
- **Churn by Tenure Group:**
  - 0-12 months: 47.68% (1,037 out of 2,175)
  - 12-24 months: 28.71% (294 out of 1,024)
  - 24-48 months: 20.39% (325 out of 1,594)
  - 48-72 months: 9.51% (213 out of 2,239)
- **Churn by Internet Service:**
  - Fiber optic: 41.89% (1,297 out of 3,096)
  - DSL: 19.00% (459 out of 2,416)
  - No internet: 7.43% (113 out of 1,520)
- **Model Evaluation (Random Forest):**
  - Accuracy: 78.39%
  - Precision (Churn): 62.24%
  - Recall (Churn): 48.48%
  - F1-Score: 54.51%
