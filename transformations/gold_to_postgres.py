import os
from pyspark.sql import SparkSession

# PostgreSQL password from environment variable
db_password = os.environ.get("RETAIL_DB_PASSWORD")

if not db_password:
    raise ValueError("RETAIL_DB_PASSWORD is not set")

# Create Spark session
spark = (
    SparkSession.builder
    .appName("GoldToPostgreSQL")
    .config("spark.jars", "/usr/share/java/postgresql.jar")
    .getOrCreate()
)

# PostgreSQL connection
jdbc_url = "jdbc:postgresql://localhost:5432/retail_warehouse"

properties = {
    "user": "retail_user",
    "password": db_password,
    "driver": "org.postgresql.Driver"
}

# Load product sales
product_df = spark.read.parquet("data/gold/product_sales")

product_df.write.jdbc(
    url=jdbc_url,
    table="product_sales",
    mode="overwrite",
    properties=properties
)

print("Product sales loaded successfully!")

# Load city sales
city_df = spark.read.parquet("data/gold/city_sales")

city_df.write.jdbc(
    url=jdbc_url,
    table="city_sales",
    mode="overwrite",
    properties=properties
)

print("City sales loaded successfully!")

spark.stop()
