# Program 1 — University Assignment Storage using HDFS

**Aim:** Create department directories, upload, inspect, move and delete assignment files in HDFS.

## Prerequisites
- Ubuntu on WSL2; Java 8 or 11; Apache Hadoop configured.
- HDFS NameNode and DataNode running (`jps` should show them).

## Run
Place the sample text files in this folder, start HDFS, then execute:
```bash
jps
hdfs dfs -mkdir -p /university/CSE /university/ISE /university/ECE
hdfs dfs -put -f input/cse_assign.txt /university/CSE/
hdfs dfs -put -f input/ise_assign.txt /university/ISE/
hdfs dfs -put -f input/ece_assign.txt /university/ECE/
hdfs dfs -ls -R /university
hdfs dfs -cat /university/CSE/cse_assign.txt
hdfs dfs -mkdir -p /university/Submitted
hdfs dfs -mv /university/CSE/cse_assign.txt /university/Submitted/
hdfs dfs -rm -skipTrash /university/ISE/ise_assign.txt
```
`-f` overwrites existing destination files. Be careful: the final `rm` permanently removes the HDFS file.

## Pseudocode
Check Hadoop daemons; create department paths; upload local files; list the hierarchy; read one file; create Submitted; move one file; delete one obsolete file.

## Expected output
Directories CSE, ISE, ECE and Submitted are listed. The CSE file appears under Submitted after the move. The ISE file is removed.
