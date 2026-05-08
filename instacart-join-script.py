from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("JoinTables").getOrCreate()
# Read tables
df1 = spark.read.format("bigquery").option(
    "table", "jberry2-cpsc482-hw1.Instacart.products").load()
df2 = spark.read.format("bigquery").option(
    "table", "jberry2-cpsc482-hw1.Instacart.aisles").load()
df3 = spark.read.format("bigquery").option(
    "table", "jberry2-cpsc482-hw1.Instacart.departments").load()
df4 = spark.read.format("bigquery").option(
    "table", "jberry2-cpsc482-hw1.Instacart.order_product_prior").load()
df5 = spark.read.format("bigquery").option(
    "table", "jberry2-cpsc482-hw1.Instacart.orders").load()

# Join tables
joined_df = df1.join(df2, on="aisle_id", how="inner")
joined_df_2 = joined_df.join(df3, on="department_id", how="inner")
joined_df_3 = df4.join(joined_df_2, on="product_id", how="inner")
joined_df_4 = joined_df_3.join(df5, on="order_id", how="inner")
# Write result
joined_df_4.write.format("bigquery").option(
    "table", "jberry2-cpsc482-hw1.Instacart.final_prior_dataset").save()
