# BigData Insight – Intelligent Retail Analytics & Demand Forecasting

An end-to-end retail analytics project that combines **Python, Apache Spark (PySpark), Machine Learning, and Streamlit** to analyze retail transactions, understand customer behavior, segment customers, and forecast future demand.

## Project Overview

BigData Insight transforms the UCI Online Retail dataset into actionable business insights. It processes transaction data, analyzes product and country performance, groups customers using RFM analysis and K-Means clustering, and predicts daily retail demand using a Random Forest model.

## Key Features

- **Data Preprocessing:** Handles missing values, duplicate records, invalid prices, and transaction cleaning.
- **Big Data Processing:** Uses PySpark for scalable transaction analysis and aggregations.
- **Product Analytics:** Identifies products with the highest revenue and sales quantities.
- **Monthly Sales Analysis:** Examines monthly revenue, quantity, and invoice trends.
- **Customer Analytics:** Calculates Recency, Frequency, and Monetary (RFM) metrics.
- **Customer Segmentation:** Applies K-Means clustering to identify customer groups.
- **Demand Forecasting:** Uses a Random Forest Regressor to forecast daily demand for the next 30 days.
- **Interactive Dashboard:** Presents insights through a Streamlit dashboard with Plotly visualizations.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Big Data | Apache Spark, PySpark |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, K-Means, Random Forest |
| Visualization | Matplotlib, Seaborn, Plotly |
| Dashboard | Streamlit |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## Dataset

**UCI Online Retail Dataset**

- Source: https://archive.ics.uci.edu/dataset/352/online+retail
- 541,909 original transaction records
- 8 columns, including InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, and Country
- Covers transactions from December 2010 to December 2011

The original dataset is not included in this repository. Download it from the source above and place the Excel file in `data/raw/`.

## Project Architecture

```text
BigData_Analytics_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
├── notebooks/
├── reports/
│
├── src/
│   ├── app.py
│   ├── clean_data.py
│   ├── data_cleaning.py
│   ├── inspect_dataset.py
│   ├── spark_analysis.py
│   ├── product_analysis.py
│   ├── monthly_analysis.py
│   ├── customer_rfm.py
│   ├── customer_segmentation.py
│   ├── visualize_segments.py
│   ├── demand_forecasting.py
│   └── test_spark.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Analytical Workflow

1. Load and inspect the retail transaction dataset.
2. Clean the data and prepare the processed dataset.
3. Use PySpark to perform transaction and revenue analysis.
4. Analyze product and monthly sales performance.
5. Calculate customer RFM metrics.
6. Apply K-Means clustering to segment customers.
7. Train and evaluate the Random Forest demand forecasting model.
8. Display results in the Streamlit dashboard.

## Model Evaluation

The current demand forecasting experiment reported:

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 6,547.21 |
| Root Mean Squared Error (RMSE) | 13,160.41 |

These values are from the current chronological test split. They represent errors in the daily quantity-demand prediction task, not percentage accuracy.

## Dashboard

The Streamlit dashboard includes:

- Overview
- Product Analytics
- Monthly Sales
- Customer Segmentation
- Demand Forecasting

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/2400031633/BigData_Insights.git
cd BigData_Insights
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the dataset

Download the UCI Online Retail Excel dataset and place it in:

```text
data/raw/Online Retail.xlsx
```

### 5. Run the data processing workflow

Run the relevant scripts from the project root:

```bash
python src/clean_data.py
python src/spark_analysis.py
python src/product_analysis.py
python src/monthly_analysis.py
python src/customer_rfm.py
python src/customer_segmentation.py
python src/visualize_segments.py
python src/demand_forecasting.py
```

### 6. Launch the dashboard

```bash
streamlit run src/app.py
```

## Future Enhancements

- Product-level demand forecasting
- Advanced forecasting models and time-series validation
- Interactive date, country, and product filters
- Cloud deployment
- Automated data pipelines

## Author

**Sri Hasini Seethepalli**

B.Tech – Computer Science and Engineering  
Specialization: Data Science & Big Data Analytics

---

*Built as a hands-on Big Data and Machine Learning project using Python, PySpark, and Streamlit.*