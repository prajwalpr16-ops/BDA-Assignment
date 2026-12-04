import os, time
import pandas as pd
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType, TimestampType

spark = SparkSession.builder.appName("FraudDetection").getOrCreate()
input_path = "/content/stream_input"
os.makedirs(input_path, exist_ok=True)

schema = StructType([
    StructField("transaction_id", IntegerType()),
    StructField("card_id", StringType()),
    StructField("amount", DoubleType()),
    StructField("city", StringType()),
    StructField("timestamp", TimestampType())
])

stream_df = (spark.readStream.schema(schema)
             .option("maxFilesPerTrigger", 1)
             .option("header", "false")
             .csv(input_path))
fraud_df = stream_df.filter(col("amount") > 50000)
query = (fraud_df.writeStream.format("console")
         .outputMode("append").option("truncate", False).start())

transactions = pd.DataFrame([
    (101, "CARD001", 5000, "Davangere", "2026-11-02 10:00:00"),
    (102, "CARD002", 75000, "Bengaluru", "2026-11-02 10:01:00"),
    (103, "CARD003", 12000, "Mysuru", "2026-11-02 10:02:00"),
    (104, "CARD004", 95000, "Mumbai", "2026-11-02 10:03:00"),
    (105, "CARD005", 3000, "Hubballi", "2026-11-02 10:04:00")
], columns=["transaction_id","card_id","amount","city","timestamp"])
transactions.to_csv(os.path.join(input_path, "transactions1.csv"), index=False, header=False)
time.sleep(10)
query.stop()
