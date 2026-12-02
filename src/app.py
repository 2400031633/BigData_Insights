
# ============================================================
# BIGDATA INSIGHT
# INTELLIGENT RETAIL ANALYTICS & DEMAND FORECASTING
# ============================================================

import os
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="BigData Insight | Retail Analytics",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# 2. PROJECT CONFIGURATION
# ============================================================

DATA_DIR = "data/processed"

CLEANED_FILE = os.path.join(
    DATA_DIR, "cleaned_retail_data.csv"
)

PRODUCT_FILE = os.path.join(
    DATA_DIR, "product_analysis.csv"
)

MONTHLY_FILE = os.path.join(
    DATA_DIR, "monthly_sales.csv"
)

CUSTOMER_FILE = os.path.join(
    DATA_DIR, "customer_segments.csv"
)

FORECAST_FILE = os.path.join(
    DATA_DIR, "demand_forecast.csv"
)

EVALUATION_FILE = os.path.join(
    DATA_DIR, "demand_evaluation.csv"
)


# ============================================================
# 3. LOAD DATA
# ============================================================

@st.cache_data
def load_csv(file_path):
    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    return pd.DataFrame()


cleaned = load_csv(CLEANED_FILE)
products = load_csv(PRODUCT_FILE)
monthly = load_csv(MONTHLY_FILE)
customers = load_csv(CUSTOMER_FILE)
forecast = load_csv(FORECAST_FILE)
evaluation = load_csv(EVALUATION_FILE)


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def find_column(df, possible_names):
    """Find a column using possible column names."""
    for name in possible_names:
        if name in df.columns:
            return name
    return None


def format_number(value):
    return f"{value:,.0f}"


def format_currency(value):
    return f"£{value:,.2f}"


def show_missing_file(filename):
    st.warning(
        f"Required file not found: {filename}. "
        "Run the corresponding analysis script first."
    )


# ============================================================
# 5. SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("📊 BigData Insight")
st.sidebar.caption("Intelligent Retail Analytics System")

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


# ============================================================
# 6. MAIN HEADER
# ============================================================

st.title("BigData Insight")
st.caption(
    "Intelligent Retail Analytics & Demand Forecasting System"
)

st.divider()


# ============================================================
# 7. OVERVIEW
# ============================================================

if page == "Overview":

    st.header("Retail Business Overview")

    if not cleaned.empty:

        revenue_col = find_column(
            cleaned,
            ["Revenue", "Total_Revenue"]
        )

        quantity_col = find_column(
            cleaned,
            ["Quantity", "Total_Quantity"]
        )

        customer_col = find_column(
            cleaned,
            ["CustomerID", "CustomerId"]
        )

        country_col = find_column(
            cleaned,
            ["Country"]
        )

        total_revenue = (
            cleaned[revenue_col].sum()
            if revenue_col else 0
        )

        total_quantity = (
            cleaned[quantity_col].sum()
            if quantity_col else 0
        )

        total_customers = (
            cleaned[customer_col].nunique()
            if customer_col else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Net Revenue",
            format_currency(total_revenue)
        )

        col2.metric(
            "Total Quantity Sold",
            format_number(total_quantity)
        )

        col3.metric(
            "Unique Customers",
            format_number(total_customers)
        )

        st.divider()

        if country_col and revenue_col:

            st.subheader("Country-wise Revenue")

            country_sales = (
                cleaned.groupby(country_col)[revenue_col]
                .sum()
                .reset_index()
                .sort_values(
                    by=revenue_col,
                    ascending=False
                )
                .head(10)
            )

            fig = px.bar(
                country_sales,
                x=country_col,
                y=revenue_col,
                color=revenue_col,
                title="Top 10 Countries by Net Revenue",
                labels={
                    country_col: "Country",
                    revenue_col: "Revenue"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if "InvoiceDate" in cleaned.columns and revenue_col:

            st.subheader("Daily Revenue Trend")

            daily = cleaned.copy()

            daily["InvoiceDate"] = pd.to_datetime(
                daily["InvoiceDate"],
                errors="coerce"
            )

            daily = daily.dropna(
                subset=["InvoiceDate"]
            )

            daily["Date"] = daily["InvoiceDate"].dt.date

            daily_sales = (
                daily.groupby("Date")[revenue_col]
                .sum()
                .reset_index()
            )

            fig = px.line(
                daily_sales,
                x="Date",
                y=revenue_col,
                title="Daily Net Revenue"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:
        show_missing_file(CLEANED_FILE)


# ============================================================
# 8. PRODUCT ANALYTICS
# ============================================================

elif page == "Product Analytics":

    st.header("Product Analytics")

    if not products.empty:

        revenue_col = find_column(
            products,
            ["Total_Revenue", "Revenue"]
        )

        description_col = find_column(
            products,
            ["Description", "Product"]
        )

        quantity_col = find_column(
            products,
            ["Total_Quantity", "Quantity"]
        )

        transaction_col = find_column(
            products,
            [
                "Total_Transactions",
                "Transaction_Count",
                "Transactions"
            ]
        )

        if revenue_col:

            top_products = (
                products.sort_values(
                    revenue_col,
                    ascending=False
                ).head(10)
            )

            st.subheader("Top 10 Products by Revenue")

            if description_col:

                fig = px.bar(
                    top_products,
                    x=revenue_col,
                    y=description_col,
                    orientation="h",
                    color=revenue_col,
                    title="Highest Revenue Products"
                )

                fig.update_layout(
                    yaxis={"categoryorder": "total ascending"}
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info(
                    "Product descriptions are unavailable."
                )

        st.subheader("Product Details")

        st.dataframe(
            products,
            use_container_width=True,
            height=400
        )

        if revenue_col:

            st.metric(
                "Total Product Revenue",
                format_currency(products[revenue_col].sum())
            )

        if quantity_col:
            st.metric(
                "Total Product Quantity",
                format_number(products[quantity_col].sum())
            )

    else:
        show_missing_file(PRODUCT_FILE)


# ============================================================
# 9. MONTHLY SALES ANALYTICS
# ============================================================

elif page == "Monthly Sales":

    st.header("Monthly Sales Analysis")

    if not monthly.empty:

        revenue_col = find_column(
            monthly,
            ["Total_Revenue", "Revenue"]
        )

        month_col = find_column(
            monthly,
            ["YearMonth", "Month"]
        )

        quantity_col = find_column(
            monthly,
            ["Total_Quantity", "Quantity"]
        )

        invoice_col = find_column(
            monthly,
            ["Total_Invoices", "Invoices"]
        )

        if month_col and revenue_col:

            st.subheader("Monthly Revenue Trend")

            fig = px.bar(
                monthly,
                x=month_col,
                y=revenue_col,
                title="Monthly Revenue",
                labels={
                    month_col: "Month",
                    revenue_col: "Revenue"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        col1, col2, col3 = st.columns(3)

        if revenue_col:
            col1.metric(
                "Total Revenue",
                format_currency(monthly[revenue_col].sum())
            )

        if quantity_col:
            col2.metric(
                "Total Quantity",
                format_number(monthly[quantity_col].sum())
            )

        if invoice_col:
            col3.metric(
                "Total Invoices",
                format_number(monthly[invoice_col].sum())
            )

        st.subheader("Monthly Sales Details")

        st.dataframe(
            monthly,
            use_container_width=True
        )

    else:
        show_missing_file(MONTHLY_FILE)


# ============================================================
# 10. CUSTOMER SEGMENTATION
# ============================================================

elif page == "Customer Segmentation":

    st.header("Customer Segmentation Analysis")

    if not customers.empty:

        cluster_col = find_column(
            customers,
            ["Cluster"]
        )

        recency_col = find_column(
            customers,
            ["Recency"]
        )

        frequency_col = find_column(
            customers,
            ["Frequency"]
        )

        monetary_col = find_column(
            customers,
            ["Monetary"]
        )

        customer_id_col = find_column(
            customers,
            ["CustomerID", "CustomerId"]
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Segmented Customers",
            format_number(len(customers))
        )

        if cluster_col:
            col2.metric(
                "Number of Clusters",
                str(customers[cluster_col].nunique())
            )

        if cluster_col:

            st.subheader("Customer Cluster Distribution")

            cluster_counts = (
                customers[cluster_col]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            cluster_counts.columns = [
                "Cluster",
                "Customer Count"
            ]

            fig = px.bar(
                cluster_counts,
                x="Cluster",
                y="Customer Count",
                color="Cluster",
                title="Customers in Each Cluster"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if recency_col and monetary_col and cluster_col:

            st.subheader("Customer Segmentation - RFM Analysis")

            fig = px.scatter(
                customers,
                x=recency_col,
                y=monetary_col,
                color=cluster_col,
                hover_data=(
                    [customer_id_col]
                    if customer_id_col else None
                ),
                title="Recency vs Monetary Value",
                labels={
                    recency_col: "Recency (Days)",
                    monetary_col: "Monetary Value"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if frequency_col and monetary_col:

            st.subheader("Customer Spending Analysis")

            fig = px.scatter(
                customers,
                x=frequency_col,
                y=monetary_col,
                color=cluster_col if cluster_col else None,
                title="Frequency vs Monetary Value"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Customer Segment Data")

        st.dataframe(
            customers,
            use_container_width=True,
            height=400
        )

    else:
        show_missing_file(CUSTOMER_FILE)


# ============================================================
# 11. DEMAND FORECASTING
# ============================================================

elif page == "Demand Forecasting":

    st.header("Retail Demand Forecasting")

    if not forecast.empty:

        forecast = forecast.copy()

        forecast["Date"] = pd.to_datetime(
            forecast["Date"],
            errors="coerce"
        )

        forecast = forecast.dropna(
            subset=["Date"]
        )

        forecast["Predicted_Demand"] = pd.to_numeric(
            forecast["Predicted_Demand"],
            errors="coerce"
        )

        forecast = forecast.dropna(
            subset=["Predicted_Demand"]
        )

        # ----------------------------------------------------
        # MODEL EVALUATION
        # ----------------------------------------------------

        if not evaluation.empty:

            evaluation = evaluation.copy()

            evaluation["Date"] = pd.to_datetime(
                evaluation["Date"],
                errors="coerce"
            )

            evaluation["Actual_Demand"] = pd.to_numeric(
                evaluation["Actual_Demand"],
                errors="coerce"
            )

            evaluation["Predicted_Demand"] = pd.to_numeric(
                evaluation["Predicted_Demand"],
                errors="coerce"
            )

            evaluation = evaluation.dropna(
                subset=[
                    "Actual_Demand",
                    "Predicted_Demand"
                ]
            )

            error = (
                evaluation["Actual_Demand"]
                - evaluation["Predicted_Demand"]
            )

            mae = error.abs().mean()

            rmse = np.sqrt(
                (error ** 2).mean()
            )

            st.subheader("Model Performance")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Mean Absolute Error (MAE)",
                f"{mae:,.2f}"
            )

            col2.metric(
                "Root Mean Squared Error (RMSE)",
                f"{rmse:,.2f}"
            )

            col3.metric(
                "Average Forecast Demand",
                f"{forecast['Predicted_Demand'].mean():,.2f}"
            )

            # Actual vs predicted chart
            st.subheader("Actual vs Predicted Demand")

            evaluation_chart = evaluation.set_index("Date")[
                [
                    "Actual_Demand",
                    "Predicted_Demand"
                ]
            ]

            fig = go.Figure()

            fig.add_trace(
                go.Scatter(
                    x=evaluation_chart.index,
                    y=evaluation_chart["Actual_Demand"],
                    mode="lines+markers",
                    name="Actual Demand"
                )
            )

            fig.add_trace(
                go.Scatter(
                    x=evaluation_chart.index,
                    y=evaluation_chart["Predicted_Demand"],
                    mode="lines+markers",
                    name="Predicted Demand"
                )
            )

            fig.update_layout(
                title="Actual vs Predicted Retail Demand",
                xaxis_title="Date",
                yaxis_title="Quantity Sold",
                hovermode="x unified"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.warning(
                "Evaluation file not found. "
                "Run demand_forecasting.py first."
            )

        # ----------------------------------------------------
        # FUTURE 30-DAY FORECAST
        # ----------------------------------------------------

        st.subheader("Next 30 Days Demand Forecast")

        fig = px.line(
            forecast,
            x="Date",
            y="Predicted_Demand",
            markers=True,
            title="Future Retail Demand Prediction"
        )

        fig.update_layout(
            xaxis_title="Forecast Date",
            yaxis_title="Predicted Quantity"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ----------------------------------------------------
        # FORECAST SUMMARY
        # ----------------------------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Predicted Demand",
            format_number(
                forecast["Predicted_Demand"].sum()
            )
        )

        col2.metric(
            "Average Daily Demand",
            format_number(
                forecast["Predicted_Demand"].mean()
            )
        )

        col3.metric(
            "Forecast Days",
            str(len(forecast))
        )

        # ----------------------------------------------------
        # FORECAST TABLE
        # ----------------------------------------------------

        st.subheader("Forecast Details")

        st.dataframe(
            forecast,
            use_container_width=True
        )

        # ----------------------------------------------------
        # DOWNLOAD FORECAST
        # ----------------------------------------------------

        csv_data = forecast.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download 30-Day Forecast CSV",
            data=csv_data,
            file_name="retail_demand_forecast.csv",
            mime="text/csv"
        )

    else:
        show_missing_file(FORECAST_FILE)


# ============================================================
# 12. FOOTER
# ============================================================

st.divider()

st.caption(
    "BigData Insight | Built using Python, Apache Spark, "
    "PySpark, Scikit-learn, Plotly and Streamlit."
)

st.caption(
    "Retail Analytics | Product Analysis | Customer Segmentation "
    "| Demand Forecasting"
)
