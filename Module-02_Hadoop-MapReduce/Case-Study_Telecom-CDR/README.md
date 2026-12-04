# Case Study — Distributed Telecom CDR Archival & Log Analytics

## Objective
Design a distributed archival and analytics pipeline for telecom Call Detail Records (CDRs), including HDFS partitioning, dropped-call filtering, custom tower-based partitioning and compressed MapReduce processing.

## Data needed
A CDR CSV with fields such as call_id, caller_id, receiver_id, tower_id, call_start, duration, call_status. The assignment's architecture references `/telecom/cdr/year=2026/month=11/CDR_202611.csv`. A real raw CDR dataset is not included in the assignment package; telecom churn is not a substitute for raw CDRs.

## Architecture / pseudocode
1. Ingest source CDR file into HDFS partitioned by year/month.
2. Validate schema and timestamps.
3. Filter failed/dropped calls.
4. Map tower IDs to keys and partition keys by tower hash.
5. Aggregate dropped-call counts and duration metrics.
6. Compress intermediate mapper output with Snappy where native codec support is installed.
7. Archive outputs by year/month and validate HDFS paths.

## Hadoop command blueprint
```bash
hdfs dfs -mkdir -p /telecom/cdr/year=2026/month=11
hdfs dfs -put CDR_202611.csv /telecom/cdr/year=2026/month=11/
hdfs dfs -ls -R /telecom/cdr
```

## Status
**Design/pseudocode documented; not an end-to-end executed implementation.** Full execution requires a compatible CDR dataset, Java mapper/reducer/partitioner source, and verified codec support.
