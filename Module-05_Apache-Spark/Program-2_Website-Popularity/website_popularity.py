from pyspark.sql import SparkSession
from pyspark.sql.functions import desc

spark = SparkSession.builder.appName("WebsitePopularity").getOrCreate()
visits = [
 (1,"/home"),(2,"/about"),(3,"/products"),(4,"/home"),(5,"/contact"),
 (6,"/products"),(7,"/home"),(8,"/services"),(9,"/products"),(10,"/home"),
 (11,"/about"),(12,"/products"),(13,"/contact"),(14,"/home"),(15,"/services"),
 (16,"/products"),(17,"/home"),(18,"/blog"),(19,"/products"),(20,"/home")
]
df = spark.createDataFrame(visits, ["Visit_ID", "Page_URL"])
df.show()
page_counts = df.groupBy("Page_URL").count()
page_counts.show()
top_pages = page_counts.orderBy(desc("count"), "Page_URL").limit(5)
print("Top 5 Most Visited Pages:")
top_pages.show()
