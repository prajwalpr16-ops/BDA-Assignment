# Case Study 2 — Intelligent Search Engine & Core Authority Indexer

## Objective
Combine iterative PageRank link authority (damping 0.85, 10 iterations) with Spark MLlib TF-IDF text features and keyword matching for query `Spark`.

## Input
Five technical document strings and nine directed edges are embedded in `pagerank_tfidf.py`, matching the assignment.

## Run
Google Colab with PySpark 4.0.5. Run the source top to bottom.

## Pseudocode
Create document and edge DataFrames; initialize rank=1/N; count outdegrees; iterate PageRank 10 times; create rank DataFrame; tokenize documents; compute HashingTF and IDF; match query term; join relevance and PageRank.

## Status
Reference implementation supplied. Verify outputs in Colab and add screenshots/logs before describing as fully executed.
