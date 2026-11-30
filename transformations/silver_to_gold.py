from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, countDistinct, desc

spark = SparkSession.builder \
    .appName("RetailGoldTransformation") \
    .master("local[*]") \
    .getOrCreate()

# Read Silver data
df = spark.read.parquet("data/silver/retail_sales")

print("===== SILVER DATA =====")
df.show()

# Product-wise sales report
product_report = df.groupBy("Product", "Category") \
    .agg(
        sum("Quantity").alias("Total_Quantity"),
        sum("Total_Amount").alias("Total_Sales"),
        countDistinct("Order_ID").alias("Number_Of_Orders")
    ) \
    .orderBy(desc("Total_Sales"))

print("===== PRODUCT-WISE SALES REPORT =====")
product_report.show()

# City-wise sales report
city_report = df.groupBy("City") \
    .agg(
        sum("Quantity").alias("Total_Quantity"),
        sum("Total_Amount").alias("Total_Sales"),
        countDistinct("Order_ID").alias("Number_Of_Orders")
    ) \
    .orderBy(desc("Total_Sales"))

print("===== CITY-WISE SALES REPORT =====")
city_report.show()

# Save Gold reports
product_report.write \
    .mode("overwrite") \
    .parquet("data/gold/product_sales")

city_report.write \
    .mode("overwrite") \
    .parquet("data/gold/city_sales")

print("===== GOLD TRANSFORMATION COMPLETED =====")
print("Total sales amount:", df.agg(sum("Total_Amount")).first()[0])

spark.stop()
