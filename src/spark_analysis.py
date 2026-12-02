
import os
import sys

# Configure Python executable for Spark workers
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count

# 1. Create Spark session
spark = SparkSession.builder \
    .appName("RetailBigDataAnalytics") \
    .master("local[*]") \
    .getOrCreate()

print("Spark started successfully!")

# 2. Load cleaned CSV dataset
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("data/processed/cleaned_retail_data.csv")

# 3. Display schema
print("\nDATASET SCHEMA:")
df.printSchema()

# 4. Count records
print("\nTOTAL RECORDS:")
print(df.count())

# 5. Display first five records
print("\nFIRST FIVE RECORDS:")
df.show(5, truncate=False)

# 6. Calculate total revenue
print("\nTOTAL REVENUE:")
df.select(sum("Revenue").alias("Total_Revenue")).show()

# 7. Top five countries by revenue
print("\nTOP FIVE COUNTRIES:")
df.groupBy("Country") \
    .agg(sum("Revenue").alias("Total_Revenue")) \
    .orderBy("Total_Revenue", ascending=False) \
    .show(5, truncate=False)

# 8. Stop Spark
spark.stop()

print("\nSPARK ANALYSIS COMPLETED!")
