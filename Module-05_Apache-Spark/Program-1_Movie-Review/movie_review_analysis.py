from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

spark = SparkSession.builder.appName("MovieReviewAnalysis").getOrCreate()
data = [
 (1, "Avengers", "Excellent movie", "Positive"),
 (2, "Titanic", "Very emotional", "Positive"),
 (3, "Joker", "Worst movie", "Negative"),
 (4, "Inception", "Amazing story", "Positive"),
 (5, "Batman", "Not interesting", "Negative"),
 (6, "Avatar", "Beautiful visuals", "Positive"),
 (7, "Frozen", "Boring movie", "Negative"),
 (8, "Interstellar", "Outstanding movie", "Positive"),
 (9, "Cars", "Not good", "Negative"),
 (10, "Coco", "Wonderful movie", "Positive")
]
columns = ["Review_ID", "Movie_Name", "Review", "Sentiment"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
df.groupBy("Sentiment").agg(count("*").alias("Total_Reviews")).show()
positive = df.filter(col("Sentiment") == "Positive").count()
negative = df.filter(col("Sentiment") == "Negative").count()
print("Positive Reviews:", positive)
print("Negative Reviews:", negative)
print("Total Reviews:", df.count())
