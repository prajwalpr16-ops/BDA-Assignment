# Program 2 — Sales Data Processing using Apache Pig

**Aim:** Load sales CSV, filter rows where amount > 10000 and display the result.

## Prerequisites
- Java 8/11; Apache Pig 0.17.0; Hadoop installed if using Hadoop mode.
- Your verified environment used Pig 0.17.0 with local mode and Hadoop 3.3.6.

## Run
From this folder:
```bash
pig -x local sales_analysis.pig
```

## Pseudocode
Load comma-separated records into `(sale_id:int, product:chararray, amount:int)`; filter amount > 10000; dump the resulting tuples.

## Expected output
```text
(102,Rice,15000)
(103,Oil,12000)
(105,Sugar,18000)
(106,Tea,11000)
```
