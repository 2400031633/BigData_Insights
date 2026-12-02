
import os
import sys

# ----------------------------------
# 1. Configure Python for Spark
# ----------------------------------

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, round, count

# ----------------------------------
# 2. Create Spark Session
# ----------------------------------

spark = SparkSession.builder \
    .appName("RetailProductAnalytics") \
    .master("local[*]") \
    .getOrCreate()

print("\nSPARK STARTED SUCCESSFULLY!")

try:

    # ----------------------------------
    # 3. Load Cleaned Dataset
    # ----------------------------------

    df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/processed/cleaned_retail_data.csv")

    print("\nDATASET LOADED SUCCESSFULLY!")

    # ----------------------------------
    # 4. Display Dataset Schema
    # ----------------------------------

    print("\nDATASET SCHEMA:")
    df.printSchema()

    # ----------------------------------
    # 5. Group Data By Product
    # ----------------------------------

    product_sales = df.groupBy(
        "StockCode", "Description"
    ).agg(
        round(sum("Revenue"), 2).alias("Total_Revenue"),
        sum("Quantity").alias("Total_Quantity"),
        count("*").alias("Total_Transactions")
    )

    # ----------------------------------
    # 6. Sort Products By Revenue
    # ----------------------------------

    top_products = product_sales.orderBy(
        "Total_Revenue",
        ascending=False
    )

    # ----------------------------------
    # 7. Display Top 10 Products
    # ----------------------------------

    print("\nTOP 10 PRODUCTS BY REVENUE:")

    top_products.show(10, truncate=False)

    # ----------------------------------
    # 8. Convert Spark Results To Pandas
    # ----------------------------------

    product_results = top_products.toPandas()

    # ----------------------------------
    # 9. Create Output Directory
    # ----------------------------------

    os.makedirs("data/processed", exist_ok=True)

    # ----------------------------------
    # 10. Save Results As CSV
    # ----------------------------------

    output_path = "data/processed/product_analysis.csv"

    product_results.to_csv(
        output_path,
        index=False
    )

    print("\nPRODUCT RESULTS SAVED SUCCESSFULLY!")

    print("\nOUTPUT FILE:")
    print(output_path)

    # ----------------------------------
    # 11. Display Final Information
    # ----------------------------------

    print("\nTOTAL PRODUCTS ANALYZED:")
    print(len(product_results))

    print("\nPRODUCT ANALYSIS COMPLETED SUCCESSFULLY!")

finally:

    # ----------------------------------
    # 12. Stop Spark Session
    # ----------------------------------

    spark.stop()

    print("\nSPARK SESSION CLOSED!")

