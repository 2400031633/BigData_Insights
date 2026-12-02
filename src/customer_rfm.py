
import os
import sys
from datetime import timedelta

# Configure Python for Spark
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    max,
    sum,
    countDistinct,
    datediff,
    lit,
    round
)

# 1. Create Spark session
spark = SparkSession.builder \
    .appName("CustomerRFMAnalysis") \
    .master("local[*]") \
    .getOrCreate()

try:

    print("\nSPARK STARTED SUCCESSFULLY!")

    # 2. Load cleaned dataset
    df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/processed/cleaned_retail_data.csv")

    # 3. Keep valid customer purchases
    # Exclude missing customers and returns
    sales = df.filter(
        (col("CustomerID").isNotNull()) &
        (col("Quantity") > 0) &
        (col("UnitPrice") > 0)
    )

    # 4. Calculate snapshot date
    latest_date = sales.agg(
        max("InvoiceDate").alias("LatestDate")
    ).first()["LatestDate"]

    snapshot_date = latest_date + timedelta(days=1)

    print("\nSNAPSHOT DATE:", snapshot_date)

    # 5. Calculate RFM values
    rfm = sales.groupBy("CustomerID").agg(

        datediff(
            lit(snapshot_date),
            max("InvoiceDate")
        ).alias("Recency"),

        countDistinct("InvoiceNo").alias("Frequency"),

        round(
            sum("Revenue"), 2
        ).alias("Monetary")

    )

    # 6. Sort customers by monetary value
    rfm = rfm.orderBy(
        "Monetary",
        ascending=False
    )

    # 7. Display first 10 customers
    print("\nTOP 10 CUSTOMERS BY MONETARY VALUE:")

    rfm.show(10, truncate=False)

    # 8. Display total customers
    print("\nTOTAL CUSTOMERS ANALYZED:")
    print(rfm.count())

    # 9. Convert aggregated results to Pandas
    rfm_results = rfm.toPandas()

    # 10. Save RFM results
    os.makedirs("data/processed", exist_ok=True)

    rfm_results.to_csv(
        "data/processed/customer_rfm.csv",
        index=False
    )

    print("\nRFM RESULTS SAVED SUCCESSFULLY!")

    print("\nCUSTOMER RFM ANALYSIS COMPLETED!")

finally:

    # 11. Stop Spark
    spark.stop()

    print("\nSPARK SESSION CLOSED!")
