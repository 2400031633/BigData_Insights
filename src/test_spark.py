
from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("BigDataAnalyticsProject") \
    .master("local[*]") \
    .getOrCreate()

# Display Spark version
print("Spark is running successfully!")

print("Spark Version:", spark.version)

# Create sample data
data = [
    (1, "Python", 90),
    (2, "Java", 85),
    (3, "SQL", 95),
    (4, "PySpark", 98)
]

columns = ["ID", "Technology", "Score"]

# Create Spark DataFrame
df = spark.createDataFrame(data, columns)

# Display the data
df.show()

# Stop Spark
spark.stop()
