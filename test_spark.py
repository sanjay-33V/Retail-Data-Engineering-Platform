from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RetailDataEngineering") \
    .master("local[*]") \
    .getOrCreate()

data = [
    (1, "Laptop", 55000),
    (2, "Mobile", 25000),
    (3, "Headphones", 3000),
    (4, "Keyboard", 1500)
]

columns = ["Product_ID", "Product_Name", "Price"]

df = spark.createDataFrame(data, columns)

print("===== RETAIL PRODUCT DATA =====")
df.show()

print("===== TOTAL PRODUCTS =====")
print(df.count())

spark.stop()
