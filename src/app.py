
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# 1. PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"

CLEANED_FILE = DATA_DIR / "cleaned_retail_data.csv"
PRODUCT_FILE = DATA_DIR / "product_analysis.csv"
MONTHLY_FILE = DATA_DIR / "monthly_sales.csv"
CUSTOMER_FILE = DATA_DIR / "customer_segments.csv"
FORECAST_FILE = DATA_DIR / "demand_forecast.csv"


# =========================================================
# 2. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="BigData Insight | Retail Analytics",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# 3. LOAD DATA
# =========================================================

@st.cache_data
def load_csv(file_path):
    if file_path.exists():
        return pd.read_csv(file_path)
    return pd.DataFrame()


retail = load_csv(CLEANED_FILE)
products = load_csv(PRODUCT_FILE)
monthly = load_csv(MONTHLY_FILE)
customers = load_csv(CUSTOMER_FILE)
forecast = load_csv(FORECAST_FILE)


# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def find_column(data, possible_names):
    """Find a column using possible column names."""
    for name in possible_names:
        if name in data.columns:
            return name
    return None


def show_missing_file(file_path):
    st.warning(
        f"Required file not found: {file_path.relative_to(PROJECT_ROOT)}. "
        "Please generate and upload the required CSV file to GitHub."
    )


def format_number(value):
    return f"{value:,.2f}"


# =========================================================
# 5. SIDEBAR
# =========================================================

st.sidebar.title("📊 BigData Insight")

st.sidebar.caption(
    "Intelligent Retail Analytics System"
)

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Overview",
        "Product Analytics",
        "Monthly Sales",
        "Customer Segmentation",
        "Demand Forecasting"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Built using Python, Apache Spark, "
    "PySpark, Scikit-learn and Streamlit."
)


# =========================================================
# 6. MAIN HEADER
# =========================================================

st.title("📊 BigData Insight")

st.caption(
    "Intelligent Retail Analytics & Demand Forecasting System"
)

st.divider()


# =========================================================
# 7. OVERVIEW
# =========================================================

if page == "Overview":

    st.header("Retail Business Overview")

    if retail.empty:
        show_missing_file(CLEANED_FILE)

    else:

        revenue_col = find_column(
            retail, ["Revenue", "revenue"]
        )

        quantity_col = find_column(
            retail, ["Quantity", "quantity"]
        )

        invoice_col = find_column(
            retail, ["InvoiceNo", "Invoice", "invoice"]
        )

        customer_col = find_column(
            retail, ["CustomerID", "CustomerId"]
        )

        if revenue_col:
            total_revenue = pd.to_numeric(
                retail[revenue_col], errors="coerce"
            ).sum()
        else:
            total_revenue = 0

        if quantity_col:
            total_quantity = pd.to_numeric(
                retail[quantity_col], errors="coerce"
            ).sum()
        else:
            total_quantity = 0

        total_transactions = (
            retail[invoice_col].nunique()
            if invoice_col else 0
        )

        total_customers = (
            retail[customer_col].nunique()
            if customer_col else 0
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Revenue",
            f"£{total_revenue:,.2f}"
        )

        col2.metric(
            "Total Quantity",
            f"{total_quantity:,.0f}"
        )

        col3.metric(
            "Transactions",
            f"{total_transactions:,}"
        )

        col4.metric(
            "Unique Customers",
            f"{total_customers:,}"
        )

        st.divider()

        if revenue_col:
            st.subheader("Revenue Distribution")

            country_col = find_column(
                retail, ["Country", "country"]
            )

            if country_col:
                country_sales = (
                    retail.groupby(country_col)[revenue_col]
                    .sum()
                    .reset_index()
                    .sort_values(
                        revenue_col,
                        ascending=False
                    )
                    .head(10)
                )

                fig = px.bar(
                    country_sales,
                    x=country_col,
                    y=revenue_col,
                    title="Top 10 Countries by Revenue",
                    labels={
                        country_col: "Country",
                        revenue_col: "Revenue (£)"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        st.subheader("Dataset Preview")

        st.dataframe(
            retail.head(10),
            use_container_width=True
        )


# =========================================================
# 8. PRODUCT ANALYTICS
# =========================================================

elif page == "Product Analytics":

    st.header("Product Performance Analysis")

    if products.empty:

        show_missing_file(PRODUCT_FILE)

    else:

        revenue_col = find_column(
            products, ["Revenue", "revenue"]
        )

        description_col = find_column(
            products, ["Description", "description"]
        )

        quantity_col = find_column(
            products, ["Quantity", "quantity"]
        )

        if revenue_col:

            products[revenue_col] = pd.to_numeric(
                products[revenue_col],
                errors="coerce"
            )

            top_products = products.nlargest(
                10, revenue_col
            )

            fig = px.bar(
                top_products,
                x=revenue_col,
                y=description_col if description_col else top_products.columns[0],
                orientation="h",
                title="Top 10 Products by Revenue"
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.metric(
                "Total Product Revenue",
                f"£{products[revenue_col].sum():,.2f}"
            )

        if quantity_col:
            products[quantity_col] = pd.to_numeric(
                products[quantity_col],
                errors="coerce"
            )

            st.subheader("Top Products by Quantity")

            quantity_products = products.nlargest(
                10, quantity_col
            )

            fig = px.bar(
                quantity_products,
                x=quantity_col,
                y=description_col if description_col else quantity_products.columns[0],
                orientation="h",
                title="Top 10 Products by Quantity Sold"
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Product Analysis Table")

        st.dataframe(
            products,
            use_container_width=True
        )


# =========================================================
# 9. MONTHLY SALES
# =========================================================

elif page == "Monthly Sales":

    st.header("Monthly Sales Analysis")

    if monthly.empty:

        show_missing_file(MONTHLY_FILE)

    else:

        date_col = find_column(
            monthly, ["YearMonth", "Month", "month"]
        )

        revenue_col = find_column(
            monthly, ["Revenue", "revenue"]
        )

        quantity_col = find_column(
            monthly, ["Quantity", "quantity"]
        )

        if date_col and revenue_col:

            monthly[revenue_col] = pd.to_numeric(
                monthly[revenue_col],
                errors="coerce"
            )

            fig = px.line(
                monthly,
                x=date_col,
                y=revenue_col,
                markers=True,
                title="Monthly Revenue Trend"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if date_col and quantity_col:

            monthly[quantity_col] = pd.to_numeric(
                monthly[quantity_col],
                errors="coerce"
            )

            fig = px.bar(
                monthly,
                x=date_col,
                y=quantity_col,
                title="Monthly Quantity Sold"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Monthly Sales Data")

        st.dataframe(
            monthly,
            use_container_width=True
        )


# =========================================================
# 10. CUSTOMER SEGMENTATION
# =========================================================

elif page == "Customer Segmentation":

    st.header("Customer Segmentation Analysis")

    if customers.empty:

        show_missing_file(CUSTOMER_FILE)

    else:

        cluster_col = find_column(
            customers, ["Cluster", "cluster"]
        )

        recency_col = find_column(
            customers, ["Recency"]
        )

        frequency_col = find_column(
            customers, ["Frequency"]
        )

        monetary_col = find_column(
            customers, ["Monetary"]
        )

        if cluster_col:

            st.subheader("Customer Distribution by Cluster")

            cluster_counts = (
                customers[cluster_col]
                .value_counts()
                .reset_index()
            )

            cluster_counts.columns = [
                "Cluster",
                "Customer Count"
            ]

            fig = px.pie(
                cluster_counts,
                names="Cluster",
                values="Customer Count",
                title="Customer Segments Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if recency_col and monetary_col and cluster_col:

            st.subheader("Customer Segmentation")

            fig = px.scatter(
                customers,
                x=recency_col,
                y=monetary_col,
                color=cluster_col,
                hover_data=[
                    col for col in
                    ["CustomerID", "Frequency"]
                    if col in customers.columns
                ],
                title="Customer Clusters: Recency vs Monetary"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Customer Segment Data")

        st.dataframe(
            customers,
            use_container_width=True
        )


# =========================================================
# 11. DEMAND FORECASTING
# =========================================================

elif page == "Demand Forecasting":

    st.header("Retail Demand Forecasting")

    if forecast.empty:

        show_missing_file(FORECAST_FILE)

    else:

        date_col = find_column(
            forecast, ["Date", "date"]
        )

        prediction_col = find_column(
            forecast,
            ["Predicted_Demand", "PredictedDemand", "Forecast"]
        )

        if date_col and prediction_col:

            forecast[date_col] = pd.to_datetime(
                forecast[date_col],
                errors="coerce"
            )

            forecast[prediction_col] = pd.to_numeric(
                forecast[prediction_col],
                errors="coerce"
            )

            forecast = forecast.dropna(
                subset=[date_col, prediction_col]
            )

            st.subheader("Predicted Daily Demand")

            fig = px.line(
                forecast,
                x=date_col,
                y=prediction_col,
                markers=True,
                title="30-Day Retail Demand Forecast"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            average_demand = forecast[
                prediction_col
            ].mean()

            st.metric(
                "Average Predicted Daily Demand",
                f"{average_demand:,.2f}"
            )

            st.subheader("Forecast Data")

            st.dataframe(
                forecast,
                use_container_width=True
            )

        else:

            st.warning(
                "The forecast CSV does not contain the "
                "expected Date and Predicted_Demand columns."
            )


# =========================================================
# 12. FOOTER
# =========================================================

st.divider()

st.caption(
    "BigData Insight | Built using Python, Apache Spark, "
    "PySpark, Scikit-learn, Plotly and Streamlit."
)

st.caption(
    "Retail Analytics | Product Analysis | Customer Segmentation "
    "| Demand Forecasting"
)
