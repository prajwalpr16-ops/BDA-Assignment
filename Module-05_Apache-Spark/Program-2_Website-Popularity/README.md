# Program 2 — Website Page Popularity Analysis using Spark

**Aim:** Aggregate twenty website visit events by URL and display the top five pages.

## Run
Run in Google Colab after installing `pyspark==4.0.5`. Execute the Python source top to bottom.

## Pseudocode
Create SparkSession; build Visit_ID/Page_URL DataFrame; group by URL; count visits; sort descending; limit 5.

## Expected top five
/home 7; /products 6; /about 2; /services 2; /contact 2. `/blog` has 1 visit and falls outside top five.
