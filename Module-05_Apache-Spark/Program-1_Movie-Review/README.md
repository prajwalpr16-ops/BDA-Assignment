# Program 1 — Movie Review Analysis using Spark

**Aim:** Create ten movie review rows, group by sentiment and count Positive/Negative records.

## Run in Colab
```python
!pip install pyspark==4.0.5
```
Then run all cells from `movie_review_analysis.py` in a notebook cell (or use `%run` after uploading the file).

## Pseudocode
Create SparkSession; build a DataFrame with Review_ID, Movie_Name, Review, Sentiment; group by Sentiment and count; separately filter/count positive and negative.

## Expected output
Total Reviews: 10; Positive Reviews: 6; Negative Reviews: 4.
