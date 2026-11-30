from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

spark = SparkSession.builder \
    .appName("RetailSilverTransformation") \
    .master("local[*]") \
    .getOrCreate()

# Read Bronze data
df = spark.read.parquet("data/bronze/retail_sales")

print("===== BRONZE DATA =====")
df.show()

print("Records before cleaning:", df.count())

# Clean spaces from text columns
df = df.withColumn("Product", trim(col("Product"))) \
       .withColumn("Category", trim(col("Category"))) \
       .withColumn("City", trim(col("City")))

# Remove records with missing required values
df = df.dropna(subset=[
    "Order_ID", "Product", "Category",
    "Quantity", "Price", "City"
])

# Remove duplicate orders
df = df.dropDuplicates(["Order_ID"])

# Keep valid sales records
df = df.filter(
    (col("Quantity") > 0) &
    (col("Price") >= 0) &
    (col("Product") != "") &
    (col("City") != "")
)

# Calculate total sales amount
df = df.withColumn(
    "Total_Amount",
    col("Quantity") * col("Price")
)

print("===== CLEANED SILVER DATA =====")
df.show()

print("===== SILVER DATA SCHEMA =====")
df.printSchema()

# Save cleaned data
df.write \
    .mode("overwrite") \
    .parquet("data/silver/retail_sales")

print("===== SILVER TRANSFORMATION COMPLETED =====")
print("Total clean records:", df.count())

spark.stop()
