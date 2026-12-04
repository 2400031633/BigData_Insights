
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"

CLEANED_FILE = DATA_DIR / "cleaned_retail_data.csv"
PRODUCT_FILE = DATA_DIR / "product_analysis.csv"
MONTHLY_FILE = DATA_DIR / "monthly_sales.csv"
CUSTOMER_FILE = DATA_DIR / "customer_segments.csv"
FORECAST_FILE = DATA_DIR / "demand_forecast.csv"

# ============================================================
# 2. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="BigData Insight | Retail Analytics",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# 3. LOAD DATA
# ============================================================

@st.cache_data
def load_csv(file_path):
    if file_path.exists():
        try:
            return pd.read_csv(file_path)
        except Exception as error:
            st.error(f"Could not read {file_path.name}: {error}")

    return pd.DataFrame()

retail = load_csv(CLEANED_FILE)
products = load_csv(PRODUCT_FILE)
monthly = load_csv(MONTHLY_FILE)
customers = load_csv(CUSTOMER_FILE)
forecast = load_csv(FORECAST_FILE)

# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def normalize_column_name(name):
    """Normalize column names for flexible matching."""
    return "".join(
        character.lower()
        for character in str(name)
        if character.isalnum()
    )

def find_column(data, possible_names):
    """Find a column even if its name uses different casing or underscores."""

    if data.empty:
        return None

    normalized_columns = {
        normalize_column_name(column): column
        for column in data.columns
    }

    for name in possible_names:
        normalized_name = normalize_column_name(name)

        if normalized_name in normalized_columns:
            return normalized_columns[normalized_name]

    return None

def show_missing_file(file_path):
    relative_path = file_path.relative_to(PROJECT_ROOT)

    st.warning(
        f"Required file not found: {relative_path}. "
        "Generate the CSV file and upload it to GitHub."
    )

def to_numeric(data, column):
    """Convert a column to numeric values safely."""
    return pd.to_numeric(data[column], errors="coerce")

# ============================================================
# 5. SIDEBAR
# ============================================================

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
    "Built using Python, Apache Spark, PySpark, "
    "Scikit-learn, Plotly and Streamlit."
)

# ============================================================
# 6. MAIN HEADER
# ============================================================

st.title("📊 BigData Insight")

st.caption(
    "Intelligent Retail Analytics & Demand Forecasting System"
)

st.divider()

# ============================================================
# 7. OVERVIEW
# ============================================================

if page == "Overview":

    st.header("Retail Business Overview")

    if retail.empty:

        show_missing_file(CLEANED_FILE)

    else:

        revenue_col = find_column(
            retail, ["Revenue"]
        )

        quantity_col = find_column(
            retail, ["Quantity"]
        )

        invoice_col = find_column(
            retail, ["InvoiceNo", "Invoice"]
        )

        customer_col = find_column(
            retail, ["CustomerID", "CustomerId"]
        )

        total_revenue = (
            to_numeric(retail, revenue_col).sum()
            if revenue_col else 0
        )

        total_quantity = (
            to_numeric(retail, quantity_col).sum()
            if quantity_col else 0
        )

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

        country_col = find_column(
            retail, ["Country"]
        )

        if revenue_col and country_col:

            st.subheader("Top 10 Countries by Revenue")

            country_sales = retail.copy()

            country_sales[revenue_col] = to_numeric(
                country_sales, revenue_col
            )

            country_sales = (
                country_sales.groupby(country_col)[revenue_col]
                .sum()
                .reset_index()
                .sort_values(revenue_col, ascending=False)
                .head(10)
            )

            fig = px.bar(
                country_sales,
                x=country_col,
                y=revenue_col,
                color=revenue_col,
                title="Revenue by Country",
                labels={
                    country_col: "Country",
                    revenue_col: "Revenue (£)"
                }
            )

            st.plotly_chart(fig, width="stretch")

        st.subheader("Dataset Preview")

        st.dataframe(
            retail.head(10),
            width="stretch"
        )

# ============================================================
# 8. PRODUCT ANALYTICS
# ============================================================

elif page == "Product Analytics":

    st.header("Product Performance Analysis")

    if products.empty:

        show_missing_file(PRODUCT_FILE)

    else:

        # Supports both Revenue and Total_Revenue
        revenue_col = find_column(
            products,
            ["Revenue", "Total_Revenue"]
        )

        # Supports both Quantity and Total_Quantity
        quantity_col = find_column(
            products,
            ["Quantity", "Total_Quantity"]
        )

        description_col = find_column(
            products,
            ["Description", "Product", "ProductName"]
        )

        stock_col = find_column(
            products,
            ["StockCode"]
        )

        if revenue_col is None and quantity_col is None:

            st.error(
                "Revenue and quantity columns were not found. "
                f"Available columns: {list(products.columns)}"
            )

        else:

            products = products.copy()

            if revenue_col:

                products[revenue_col] = to_numeric(
                    products, revenue_col
                )

                top_products = (
                    products.nlargest(10, revenue_col)
                    .sort_values(revenue_col, ascending=True)
                )

                st.subheader("Top 10 Products by Revenue")

                fig = px.bar(
                    top_products,
                    x=revenue_col,
                    y=description_col if description_col else stock_col,
                    orientation="h",
                    color=revenue_col,
                    title="Top 10 Products by Revenue",
                    labels={
                        revenue_col: "Revenue (£)",
                        description_col or stock_col: "Product"
                    }
                )

                st.plotly_chart(fig, width="stretch")

                st.metric(
                    "Total Product Revenue",
                    f"£{products[revenue_col].sum():,.2f}"
                )

            if quantity_col:

                products[quantity_col] = to_numeric(
                    products, quantity_col
                )

                quantity_products = (
                    products.nlargest(10, quantity_col)
                    .sort_values(quantity_col, ascending=True)
                )

                st.subheader("Top 10 Products by Quantity Sold")

                fig = px.bar(
                    quantity_products,
                    x=quantity_col,
                    y=description_col if description_col else stock_col,
                    orientation="h",
                    color=quantity_col,
                    title="Top 10 Products by Quantity",
                    labels={
                        quantity_col: "Quantity Sold",
                        description_col or stock_col: "Product"
                    }
                )

                st.plotly_chart(fig, width="stretch")

            st.subheader("Product Analysis Table")

            st.dataframe(
                products,
                width="stretch"
            )

# ============================================================
# 9. MONTHLY SALES
# ============================================================

elif page == "Monthly Sales":

    st.header("Monthly Sales Analysis")

    if monthly.empty:

        show_missing_file(MONTHLY_FILE)

    else:

        date_col = find_column(
            monthly,
            ["YearMonth", "Month", "Date"]
        )

        revenue_col = find_column(
            monthly,
            ["Revenue", "Total_Revenue"]
        )

        quantity_col = find_column(
            monthly,
            ["Quantity", "Total_Quantity"]
        )

        if date_col is None:

            st.error(
                "Month column not found. "
                f"Available columns: {list(monthly.columns)}"
            )

        else:

            monthly = monthly.copy()

            monthly[date_col] = monthly[date_col].astype(str)

            if revenue_col:

                monthly[revenue_col] = to_numeric(
                    monthly, revenue_col
                )

                st.subheader("Monthly Revenue Trend")

                fig = px.line(
                    monthly,
                    x=date_col,
                    y=revenue_col,
                    markers=True,
                    title="Monthly Revenue Trend",
                    labels={
                        date_col: "Month",
                        revenue_col: "Revenue (£)"
                    }
                )

                fig.update_layout(
                    xaxis_title="Month",
                    yaxis_title="Revenue (£)"
                )

                st.plotly_chart(fig, width="stretch")

                total_monthly_revenue = monthly[
                    revenue_col
                ].sum()

                st.metric(
                    "Total Revenue",
                    f"£{total_monthly_revenue:,.2f}"
                )

            if quantity_col:

                monthly[quantity_col] = to_numeric(
                    monthly, quantity_col
                )

                st.subheader("Monthly Quantity Sold")

                fig = px.bar(
                    monthly,
                    x=date_col,
                    y=quantity_col,
                    color=quantity_col,
                    title="Monthly Quantity Sold",
                    labels={
                        date_col: "Month",
                        quantity_col: "Quantity"
                    }
                )

                st.plotly_chart(fig, width="stretch")

            st.subheader("Monthly Sales Data")

            st.dataframe(
                monthly,
                width="stretch"
            )

# ============================================================
# 10. CUSTOMER SEGMENTATION
# ============================================================

elif page == "Customer Segmentation":

    st.header("Customer Segmentation Analysis")

    if customers.empty:

        show_missing_file(CUSTOMER_FILE)

    else:

        cluster_col = find_column(
            customers, ["Cluster"]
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
                .rename_axis("Cluster")
                .reset_index(name="Customer Count")
            )

            fig = px.pie(
                cluster_counts,
                names="Cluster",
                values="Customer Count",
                title="Customer Segments Distribution",
                hole=0.35
            )

            st.plotly_chart(fig, width="stretch")

        if (
            recency_col
            and monetary_col
            and cluster_col
        ):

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

            st.plotly_chart(fig, width="stretch")

        if frequency_col and monetary_col:

            st.subheader("Customer Frequency vs Spending")

            fig = px.scatter(
                customers,
                x=frequency_col,
                y=monetary_col,
                color=cluster_col if cluster_col else None,
                title="Customer Purchase Behaviour"
            )

            st.plotly_chart(fig, width="stretch")

        st.subheader("Customer Segment Data")

        st.dataframe(
            customers,
            width="stretch"
        )

# ============================================================
# 11. DEMAND FORECASTING
# ============================================================

elif page == "Demand Forecasting":

    st.header("Retail Demand Forecasting")

    if forecast.empty:

        show_missing_file(FORECAST_FILE)

    else:

        date_col = find_column(
            forecast, ["Date", "Forecast_Date"]
        )

        prediction_col = find_column(
            forecast,
            [
                "Predicted_Demand",
                "PredictedDemand",
                "Forecast",
                "Predicted_Quantity"
            ]
        )

        if date_col and prediction_col:

            forecast = forecast.copy()

            forecast[date_col] = pd.to_datetime(
                forecast[date_col],
                errors="coerce"
            )

            forecast[prediction_col] = to_numeric(
                forecast, prediction_col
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
                title="30-Day Retail Demand Forecast",
                labels={
                    date_col: "Date",
                    prediction_col: "Predicted Quantity"
                }
            )

            st.plotly_chart(fig, width="stretch")

            average_demand = forecast[
                prediction_col
            ].mean()

            total_predicted_demand = forecast[
                prediction_col
            ].sum()

            col1, col2 = st.columns(2)

            col1.metric(
                "Average Predicted Daily Demand",
                f"{average_demand:,.2f}"
            )

            col2.metric(
                "Total Predicted Demand",
                f"{total_predicted_demand:,.0f}"
            )

            st.subheader("Forecast Data")

            st.dataframe(
                forecast,
                width="stretch"
            )

        else:

            st.error(
                "The forecast CSV does not contain the "
                "expected date and prediction columns. "
                f"Available columns: {list(forecast.columns)}"
            )

# ============================================================
# 12. FOOTER
# ============================================================

st.divider()

st.caption(
    "BigData Insight | Built using Python, Apache Spark, "
    "PySpark, Scikit-learn, Plotly and Streamlit."
)

st.caption(
    "Retail Analytics | Product Analysis | "
    "Customer Segmentation | Demand Forecasting"
)