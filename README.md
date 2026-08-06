# UK E-commerce Customer Analytics Project

An end-to-end data science and business intelligence project focusing on transaction data from a UK-based online retail store. This project cleans raw transactions, performs exploratory data analysis (EDA), segments customers using Recency, Frequency, and Monetary (RFM) analysis, tracks monthly retention using Cohort Analysis, and structures datasets for Tableau visualization.

---

## 📂 Key Deliverables

*   📄 **[Project Presentation PDF (UK-E-commerce-Customer-Analytics.pdf)](UK-E-commerce-Customer-Analytics.pdf)** ── Executive slides summarizing goals, methodology, results, and strategic suggestions.
*   📊 **[Interactive Web Dashboard (dashboard.html)](dashboard.html)** ── A self-contained, responsive analytics dashboard featuring 6 interactive charts with tooltips and print-to-PDF styles.
*   📝 **[Comprehensive Project Report (report.pdf)](report.pdf)** ── A 7-page publication-quality LaTeX report detailing our preprocessing, EDA, RFM, and cohort modeling findings.

---

## 📋 Project Architecture

```mermaid
graph TD
    A[Raw Data: ecommerce_data.csv] --> B[Step 1: Data Cleaning - clean.py]
    B --> C[Cleaned Data: ecommerce_cleaned.csv]
    C --> D[Step 2: Exploratory Analysis - eda.py]
    C --> E[Step 3: Advanced Analysis - advanced_analysis.py]
    E --> F[rfm_segments.csv]
    E --> G[cohort_retention.csv]
    E --> H[Tableau Dashboard Views]
```

---

## 🚀 Key Insights & Findings

### 1. Sales Trends
- **Overall Revenue:** $8,911,407.90 (after removing cancellations and invalid entries).
- **Peak Revenue Month:** **November 2011** ($1,161,817.38) followed by October 2011.
- **Top Country:** The **United Kingdom** dominates the business, representing over **82%** ($7,308,391.55) of total sales.

### 2. Customer Segmentation (RFM Analysis)
We scored customers from 1-5 on Recency, Frequency, and Monetary parameters and segmented them:
- **Champions (962 customers):** Recent, frequent, and high-spending shoppers.
- **Loyal Customers (758 customers):** Standard high-frequency buyers.
- **Hibernating (949 customers):** Past high-value customers who haven't purchased in a long time.
- **At Risk (529 customers):** High-spending customers who haven't returned recently.

### 3. Customer Retention (Cohort Analysis)
Monthly retention cohorts show:
- Customers acquired in **December 2010** have the highest long-term retention, averaging **~35-50%** activity in subsequent months.
- Newer cohorts (mid-2011) show a baseline retention of **~15-25%** in the first few months.

---

## 📂 File Structure

- `explore.py`: Basic data inspection script.
- `clean.py`: Cleans raw transactions (removes cancellations, drops missing CustomerID, filters negative prices).
- `eda.py`: Performs Exploratory Data Analysis and generates baseline plots.
- `advanced_analysis.py`: Runs RFM segmentation, monthly cohort retention analysis, and outputs flat CSVs for Tableau.
- `exploration.ipynb`: A unified Jupyter Notebook containing all the analysis steps.
- `01_monthly_sales.png`, `02_top_products_qty.png`, `03_top_products_revenue.png`, `04_top_countries.png`: Baseline EDA charts.
- `05_rfm_segments.png`: RFM segment breakdown plot.
- `06_cohort_retention.png`: Cohort retention heatmap.

---

## 📊 Tableau Dashboard Integration

The project outputs 4 optimized flat CSV files located in the repository directory, ready to be connected as data sources in Tableau:
1. `tableau_rfm.csv`: Customer IDs mapped to their RFM scores and segments.
2. `tableau_cohorts.csv`: Flat table showing cohort month, index, cohort size, active customer count, and retention rate.
3. `tableau_daily_sales.csv`: Daily revenue, quantities, and transaction counts aggregated by country.
4. `tableau_product_perf.csv`: Revenue, quantities, and transaction counts aggregated by product and country.

---

## 🛠️ How to Run

1. Clone this repository.
2. Place the raw dataset file as `ecommerce_data.csv` in the root folder.
3. Run the scripts sequentially:
   ```bash
   python clean.py
   python eda.py
   python advanced_analysis.py
   ```
4. Alternatively, launch Jupyter Notebook and open `exploration.ipynb`:
   ```bash
   jupyter notebook
   ```
