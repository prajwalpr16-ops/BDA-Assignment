# Program 1 — Employee Salary Analysis using Apache Hive

**Aim:** Create Employee table, insert five employee rows and query salary > ₹50,000.

## Prerequisites
- Ubuntu/WSL2; Java 8/11; Hadoop configured and HDFS running.
- Apache Hive. Your verified environment: Hive 4.0.1, Hadoop 3.3.6, Java 8, embedded Derby Metastore and Beeline/HiveServer2.
- Assignment lists Hadoop 3.4.3; do not replace a working local setup solely to match this.

## Run
Start HDFS/YARN as configured. Create HDFS warehouse if not already present:
```bash
hdfs dfs -mkdir -p /user/hive/warehouse
hdfs dfs -chmod 777 /user/hive/warehouse
```
Start HiveServer2 and connect through Beeline according to your local setup. Run:
```sql
CREATE DATABASE IF NOT EXISTS BDA;
USE BDA;
```
Then execute `employee_salary.hql` in Beeline:
```bash
beeline -u jdbc:hive2://localhost:10000/default -f employee_salary.hql
```
Adjust JDBC URL if your HiveServer2 uses a different host/port.

## Expected filtered rows
Rahul IT 60000; Anil Finance 75000; Sneha IT 52000.
