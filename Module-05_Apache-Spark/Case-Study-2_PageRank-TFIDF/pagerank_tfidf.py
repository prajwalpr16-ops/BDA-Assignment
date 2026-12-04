from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, split, size, max as spark_max, desc
from pyspark.ml.feature import Tokenizer, HashingTF, IDF
import builtins

spark = SparkSession.builder.appName("PageRankSearchEngine").getOrCreate()
documents = [
 (1, "Spark Big Data Processing Framework"),
 (2, "Python Programming and Machine Learning"),
 (3, "Big Data Analytics using Spark"),
 (4, "Machine Learning and Artificial Intelligence"),
 (5, "Spark Data Processing and Analytics")
]
doc_df = spark.createDataFrame(documents, ["doc_id", "content"])
links = [(1,2),(1,3),(2,3),(2,4),(3,1),(3,5),(4,5),(5,1),(5,3)]
link_df = spark.createDataFrame(links, ["source", "destination"])

N = doc_df.count()
damping = 0.85
ranks = {i: 1.0/N for i in range(1, N+1)}
outdegrees = {r["source"]: r["count"] for r in link_df.groupBy("source").count().collect()}
edges = [(r["source"], r["destination"]) for r in link_df.collect()]
for _ in range(10):
    new_ranks = {i: (1-damping)/N for i in range(1, N+1)}
    for source, destination in edges:
        new_ranks[destination] += damping * ranks[source] / outdegrees[source]
    ranks = new_ranks

print("PageRank Scores:")
for doc_id, score in ranks.items():
    print(doc_id, builtins.round(score, 4))

rank_df = spark.createDataFrame([(k, float(v)) for k,v in ranks.items()], ["doc_id","PageRank"])
tokenizer = Tokenizer(inputCol="content", outputCol="words")
words_df = tokenizer.transform(doc_df)
hashing = HashingTF(inputCol="words", outputCol="rawFeatures", numFeatures=100)
featurized = hashing.transform(words_df)
idf_model = IDF(inputCol="rawFeatures", outputCol="tfidf").fit(featurized)
tfidf_df = idf_model.transform(featurized)
tfidf_df.select("doc_id","content","tfidf").show(truncate=False)

keyword = "Spark"
matches = doc_df.filter(lower(col("content")).contains(keyword.lower()))
print("Documents matching keyword:", keyword)
matches.show(truncate=False)

keyword_scores = doc_df.withColumn(
    "Relevance",
    size(split(lower(col("content")), " ")).cast("double") * 0.0
)
# Count exact query-token occurrences without using Python UDFs.
from pyspark.sql.functions import expr
keyword_scores = doc_df.withColumn(
    "Relevance",
    expr("size(filter(split(lower(content), ' '), x -> x = 'spark'))").cast("double")
)
combined = keyword_scores.join(rank_df, "doc_id")
max_relevance = combined.agg(spark_max("Relevance")).first()[0] or 1.0
combined = combined.withColumn(
    "Normalized_Relevance",
    col("Relevance") / (max_relevance if max_relevance else 1.0)
)
combined = combined.withColumn(
    "Hybrid_Score",
    0.5 * col("PageRank") + 0.5 * col("Normalized_Relevance")
)
combined.orderBy(desc("Hybrid_Score")).show(truncate=False)
