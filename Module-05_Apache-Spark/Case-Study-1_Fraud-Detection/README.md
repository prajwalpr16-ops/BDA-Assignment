# Case Study 1 — Real-Time Fraud Detection & Financial Stream Processing

## Objective
Read incoming transaction CSV files as a Spark Structured Streaming source and flag transactions above ₹50,000.

## Prerequisites
Google Colab; PySpark 4.0.5; pandas; writable streaming input directory.

## Run outline
Create input directory; define explicit StructType; use `spark.readStream.schema(schema).option("maxFilesPerTrigger",1).csv(input_path)`; filter amount > 50000; write to console; create a CSV file in the watched directory; wait for a micro-batch; stop query.

## Assignment sample
101 CARD001 5000 Davangere
102 CARD002 75000 Bengaluru
103 CARD003 12000 Mysuru
104 CARD004 95000 Mumbai
105 CARD005 3000 Hubballi

Expected flagged transactions: 102 and 104.

## Status
Assignment source code and sample data flow documented. Re-run in a fresh Colab notebook, verify the streaming console output, and save the log before marking the case study fully executed.
