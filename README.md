# BigData Insight – Intelligent Retail Analytics & Demand Forecasting System

An end-to-end Big Data Analytics project that transforms retail transaction data into meaningful business insights using **Python, PySpark, Machine Learning, and Streamlit**.

## Live Dashboard

Explore the deployed application:

**[Open BigData Insight Dashboard](https://bigdatainsights-wbvje54xwbg6kmlkyd6ask.streamlit.app/)**

## Project Overview

BigData Insight is an intelligent retail analytics platform designed to analyze large-scale retail transaction data, understand customer purchasing behavior, identify high-performing products, segment customers, and forecast future demand.

The project uses Apache Spark for distributed data processing, Python for data analysis, machine learning for customer segmentation and demand forecasting, and Streamlit to present the results through an interactive dashboard.

## Objectives

- Process and analyze large-scale retail transaction data.
- Clean and transform raw retail datasets.
- Identify top-performing products and sales trends.
- Analyze customer purchasing patterns using RFM analysis.
- Segment customers using K-Means clustering.
- Forecast future product demand using machine learning.
- Present business insights through an interactive dashboard.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Big Data Processing | Apache PySpark |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Dashboard | Streamlit |
| Development Environment | VS Code |
| Version Control | Git, GitHub |
| Dataset Format | Excel, CSV |

## Dataset

**Online Retail Dataset – UCI Machine Learning Repository**

The project uses the Online Retail dataset, which contains transactional records from a UK-based online retail business.

Dataset details:
- 541,909 original transaction records.
- 8 original attributes.
- Transaction period: December 2010 – December 2011.
- Includes product descriptions, quantities, prices, invoice details, and customer information.

Dataset source:

[UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)

## Project Architecture

```text
              Online Retail Dataset
                       |
                       v
               Data Preprocessing
                       |
                       v
              Data Cleaning using
                Python / Pandas
                       |
                       v
             Big Data Processing
                  PySpark
                       |
          +------------+------------+
          |            |            |
          v            v            v
     Product       Customer       Monthly
     Analysis       RFM           Sales
          |            |            |
          |            v            |
          |       K-Means            |
          |      Clustering          |
          |            |             |
          +------------+-------------+
                       |
                       v
               Demand Forecasting
               Random Forest Model
                       |
                       v
                Processed Results
                       |
                       v
               Streamlit Dashboard
                       |
                       v
                 Business Insights
```

## Key Features

### 1. Data Preprocessing and Cleaning
- Handles missing values.
- Removes duplicate records.
- Filters invalid transaction records.
- Identifies product returns.
- Calculates transaction revenue.
- Generates a cleaned dataset for further analysis.

### 2. Big Data Processing with PySpark
- Uses Apache Spark for processing retail transaction data.
- Performs distributed data transformations.
- Aggregates transaction information.
- Generates analytical datasets for downstream modules.

### 3. Product Analytics
- Analyzes product-wise revenue.
- Identifies top-performing products.
- Compares product quantities and sales.
- Displays product performance through visualizations.

### 4. Monthly Sales Analysis
- Analyzes monthly revenue trends.
- Identifies sales patterns over time.
- Provides visual insights into retail performance.

### 5. Customer Segmentation
- Performs RFM analysis using:
  - Recency
  - Frequency
  - Monetary Value
- Applies K-Means clustering.
- Groups customers based on purchasing behavior.
- Generates customer segment summaries.

### 6. Demand Forecasting
- Uses a Random Forest Regression model.
- Analyzes historical daily demand.
- Generates forecasts for the next 30 days.
- Evaluates predictions using MAE and RMSE.

*Note: The forecasting component is an experimental baseline using the available historical dataset. Its predictions should not be treated as guaranteed future demand.*

### 7. Interactive Dashboard
The Streamlit dashboard provides the following sections:

- **Overview:** Key business metrics and retail performance.
- **Product Analytics:** Product-wise revenue and quantity insights.
- **Monthly Sales:** Monthly sales trends and visualizations.
- **Customer Segmentation:** Customer groups and RFM insights.
- **Demand Forecasting:** Historical demand and future predictions.

## Project Structure

```text
BigData_Analytics_Project/
│
├── data/
│   ├── raw/
│   │   └── Online Retail.xlsx
│   │
│   └── processed/
│       ├── cleaned_retail_data.csv
│       ├── product_analysis.csv
│       ├── monthly_sales.csv
│       ├── customer_rfm.csv
│       ├── customer_segments.csv
│       ├── cluster_summary.csv
│       ├── daily_demand.csv
│       ├── demand_forecast.csv
│       └── demand_evaluation.csv
│
├── src/
│   ├── test_spark.py
│   ├── inspect_dataset.py
│   ├── data_cleaning.py
│   ├── clean_data.py
│   ├── spark_analysis.py
│   ├