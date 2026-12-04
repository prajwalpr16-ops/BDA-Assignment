# Module 4 Case Studies

## 1. High-Volume Financial Clickstream ETL Pipeline (Apache Pig)
**Goal:** Load banking web logs from HDFS, filter invalid requests and bots, hash/mask client IPs through a Java UDF, and store sanitized logs.

Assignment Pig Latin blueprint:
```pig
REGISTER 'clickstream-udf.jar';
DEFINE MaskIP com.bda.udf.MaskIP();

raw_logs = LOAD '/banking/clickstream_raw.log' USING PigStorage(' ')
  AS (ip_address:chararray, timestamp:chararray, http_method:chararray,
      request_url:chararray, status_code:int, user_agent:chararray);

valid_logs = FILTER raw_logs BY timestamp IS NOT NULL AND status_code == 200
  AND NOT (user_agent MATCHES '.*bot.*');

sanitized = FOREACH valid_logs GENERATE
  MaskIP(ip_address) AS masked_ip, timestamp, http_method, request_url, status_code;

STORE sanitized INTO '/banking/clickstream_sanitized' USING PigStorage(',');
```
**Status:** Blueprint documented; requires raw log data, Java UDF source/JAR, and end-to-end validation.

## 2. Enterprise Retail Data Warehouse & BI Platform (Apache Hive)
**Goal:** Create ORC table with partitioning by year/month, 8 buckets by product category, nested item array/struct and monthly revenue ranking.

```sql
CREATE TABLE IF NOT EXISTS Retail_Orders_ORC (
  order_id STRING,
  product_category STRING,
  items ARRAY<STRUCT<item_id:INT, quantity:INT, price:DOUBLE>>,
  total_amount DOUBLE
)
PARTITIONED BY (transaction_year STRING, transaction_month STRING)
CLUSTERED BY (product_category) INTO 8 BUCKETS
STORED AS ORC
TBLPROPERTIES ("orc.compress"="ZLIB");

SELECT product_category, transaction_month,
       SUM(total_amount) AS monthly_revenue,
       RANK() OVER (PARTITION BY transaction_month ORDER BY SUM(total_amount) DESC) AS category_rank
FROM Retail_Orders_ORC
GROUP BY product_category, transaction_month;
```
**Status:** Blueprint documented; requires transformed Online Retail data, partitioned data loading, and query validation.
