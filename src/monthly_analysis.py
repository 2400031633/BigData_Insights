
import os
import sys

# Configure Python for Spark
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    sum,
    countDistinct,
    date_format,
    round
)

# 1. Create Spark session
spark = SparkSession.builder \
    .appName("MonthlySalesAnalytics") \
    .master("local[*]") \
    .getOrCreate()

try:

    print("\nSPARK STARTED SUCCESSFULLY!")

    # 2. Load cleaned dataset
    df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/processed/cleaned_retail_data.csv")

    # 3. Extract year and month
    df = df.withColumn(
        "YearMonth",
        date_format("InvoiceDate", "yyyy-MM")
    )

    # 4. Group sales by month
    monthly_sales = df.groupBy("YearMonth").agg(
        round(sum("Revenue"), 2).alias("Total_Revenue"),
        sum("Quantity").alias("Total_Quantity"),
        countDistinct("InvoiceNo").alias("Total_Invoices")
    )

    # 5. Sort by month
    monthly_sales = monthly_sales.orderBy("YearMonth")

    # 6. Display monthly sales
    print("\nMONTHLY SALES ANALYSIS:")

    monthly_sales.show(20, truncate=False)

    # 7. Find highest revenue month
    print("\nHIGHEST REVENUE MONTH:")

    monthly_sales.orderBy(
        "Total_Revenue",
        ascending=False
    ).show(1, truncate=False)

    # 8. Save results
    os.makedirs("data/processed", exist_ok=True)

    monthly_results = monthly_sales.toPandas()

    monthly_results.to_csv(
        "data/processed/monthly_sales.csv",
        index=False
    )

    print("\nMONTHLY SALES CSV SAVED!")

    print("\nMONTHLY ANALYSIS COMPLETED!")

finally:

    # 9. Stop Spark
    spark.stop()

    print("\nSPARK SESSION CLOSED!")
