from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RetailBronzeIngestion") \
    .master("local[*]") \
    .getOrCreate()

# Read raw retail sales data
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("data/retail_sales.csv")

print("===== RAW RETAIL DATA =====")
df.show()

print("===== DATA SCHEMA =====")
df.printSchema()

# Save raw data into Bronze layer
df.write \
    .mode("overwrite") \
    .parquet("data/bronze/retail_sales")

print("===== BRONZE INGESTION COMPLETED =====")
print("Total records:", df.count())

spark.stop()
