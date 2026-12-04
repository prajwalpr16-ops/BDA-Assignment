# Module 5 — In-Memory Distributed Computing with Apache Spark, Structured Streaming & Graph Algorithms

## Environment
The assignment uses Google Colab, Python 3.13 and PySpark 4.0.5 (Py4J 0.10.9.9). Your Colab runtime confirmed PySpark 4.0.5 installed.

## Run the practicals
1. Open Google Colab: https://colab.research.google.com/
2. Upload/open each `.ipynb` notebook or copy the `.py` cells into notebook cells in order.
3. Run the installation cell if PySpark is not installed:
   `!pip install pyspark==4.0.5`
4. Run all cells from top to bottom. A fresh Colab runtime may require reinstalling dependencies.
5. Save notebook outputs and download `.ipynb` files for repository evidence.

## Programs
- Program 1: Movie Review Analysis using Spark — ten sample reviews; expected Positive=6 and Negative=4.
- Program 2: Website Page Popularity Analysis — twenty visits; top page counts `/home` 7, `/products` 6, `/about` 2, `/services` 2, `/contact` 2.

## Case studies
- Real-Time Fraud Detection & Financial Stream Processing — Structured Streaming reads new CSV files and flags amount > 50000.
- Intelligent Search Engine & Core Authority Indexer — PageRank (10 iterations, damping 0.85) and MLlib TF-IDF; hybrid ranking for query “Spark”.

## Status
The two notebook practicals were executed in Colab according to the user's earlier screenshots. Case-study design/code is supplied from the assignment, but streaming and search case-study outputs should be re-run and captured before claiming full end-to-end validation.
