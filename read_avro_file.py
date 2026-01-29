from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Read Avro Example") \
    .config("spark.jars.packages", "org.apache.spark:spark-avro_2.12:3.5.0") \
    .config("spark.hadoop.io.native.lib.available", "false") \
    .config("spark.hadoop.io.native.lib.enabled", "false") \
    .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem") \
    .getOrCreate()

avro_path = "user_events.avro"

df = spark.read.format("avro").load(avro_path)

df.write.mode("overwrite").option("header", "true").csv("output/user_events_csv")

df.show(truncate=False)
df.printSchema()
