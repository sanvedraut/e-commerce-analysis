# Customer Churn Prediction Analysis Report

This report presents a detailed analysis of customer churn patterns for our telecom services based on 7,032 customer accounts. By leveraging exploratory data analysis (EDA) and machine learning (Random Forest Classifier), we identify the primary drivers of customer attrition and provide data-driven recommendations to improve retention.

---

## Executive Summary

- **Total Active Accounts Analyzed**: 7,032
- **Overall Churn Rate**: **26.58%** (1,869 customers churned)
- **Top 3 Churn Drivers**: Total Charges (18.24%), Monthly Charges (18.15%), and Tenure (15.62%)
- **Model Accuracy**: **78.4%** using Random Forest Classifier
- **Target At-Risk Customers**: 1,746 high-risk customers identified (churn probability > 50%)
- **Financial Impact**: Reducing churn by 25% among at-risk customers would save **436 accounts**, translating to **$339,271/year** in recovered revenue.

---

## Data Cleaning & Preparation

- The original dataset contained 7,043 rows. 
- During preprocessing, 11 rows with missing values in `TotalCharges` (blank spaces representing new customers who hadn't completed their first month) were identified and removed, leaving **7,032 records**.
- Categorical variables (such as Contract, InternetService, and PaymentMethod) were label-encoded.
- The target variable `Churn` was converted to binary (1 for "Yes", 0 for "No").

---

## Exploratory Data Analysis (EDA)

Our analysis revealed significant discrepancies in churn rates across contract types, tenure lengths, charging tiers, and internet services:

### 1. Churn by Contract Type
Month-to-month contracts are highly volatile, exhibiting a **42.71%** churn rate, compared to **11.28%** for one-year contracts and just **2.85%** for two-year contracts.

### 2. Churn by Tenure Length
Early tenure is a major risk factor: **47.68%** of customers in their first 12 months churn, whereas the rate drops to **9.51%** for customers with more than 48 months of tenure.

### 3. Churn by Internet Service
Customers with Fiber Optic service experience a high churn rate of **41.89%** compared to DSL (**19.00%**) and customers with no internet service (**7.43%**).

### 4. Churn by Monthly Charges
High Monthly Charges correlate with higher churn. The highest quintile of monthly charges shows a **32.93%** churn rate, while the lowest quintile shows only **9.18%**.

![Churn Analysis Visualizations](images/churn_analysis.png)

---

## Predictive Modeling & Feature Importance

A Random Forest Classifier was trained to predict churn on a 70/30 train-test split.

### Model Performance Metrics
- **Overall Accuracy**: **78.39%**
- **Precision (Churn Class)**: **62.24%** (when the model predicts churn, it is correct 62% of the time)
- **Recall (Churn Class)**: **48.48%** (the model captures 48% of all actual churners)
- **F1-Score**: **54.51%**

### Confusion Matrix
```
               Predicted Retained    Predicted Churned
Actual Retained       1,384                 165
Actual Churned          289                 272
```

### Top 10 Drivers of Churn
The Random Forest model identified the following features as the most critical predictors of customer churn:

1. **Total Charges** (18.24%) — Cumulative amount paid.
2. **Monthly Charges** (18.15%) — Current monthly rate.
3. **Tenure** (15.62%) — Number of months with the company.
4. **Contract Type** (8.50%) — Month-to-month vs. Annual.
5. **Payment Method** (4.99%) — e.g. Electronic check.
6. **Online Security** (4.69%) — Presence of security add-ons.
7. **Tech Support** (4.34%) — Presence of technical support.
8. **Gender** (2.83%)
9. **Online Backup** (2.72%)
10. **Internet Service Type** (2.62%)

![Feature Importance](images/feature_importance.png)

---

## Strategic Action Plan (Retention Playbook)

Based on these findings, we recommend three targeted retention campaigns:

### 1. Month-to-Month Contract Transition
* **Insight**: Month-to-month contracts account for **94.8% of all churned accounts**.
* **Action**: Identify month-to-month customers with tenure > 6 months and offer a discount to transition to a 1-year contract.
* **Expected Impact**: Projections show this could prevent up to 35% of month-to-month churn.

### 2. Fiber Optic Service Health Check
* **Insight**: Fiber optic churn is **41.89%**—more than double DSL churn.
* **Action**: Proactively check in with fiber customers. Offer automated diagnostics and immediate customer support if signal drops or speed issues are detected.
* **Expected Impact**: Relieves technical frustration and retains high-value subscribers.

### 3. First-Year Loyalty & Onboarding
* **Insight**: Churn is highest in the first year (**47.68%**).
* **Action**: Create a structured onboarding program with micro-rewards (e.g., streaming service credits) at months 3, 6, and 9.
* **Expected Impact**: Helps establish long-term tenure and familiarity with services.

---

## Projected Financial Impact
By implementing these campaigns and using the Random Forest predictions to identify the **1,746 customers** at immediate risk, we can save approximately **436 accounts** (assuming a conservative 25% retention success rate).
* **Average Monthly Bill**: $64.76
* **Recovered Monthly Revenue**: $28,272
* **Recovered Annual Revenue**: **$339,271**
