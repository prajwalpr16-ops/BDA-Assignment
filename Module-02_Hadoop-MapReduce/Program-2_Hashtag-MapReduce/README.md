# Program 2 — Social Media Hashtag Frequency using Hadoop MapReduce

**Aim:** Count hashtag occurrences from social-media-style text.

## Prerequisites
- Ubuntu/WSL2, Java 8 or 11, Hadoop 3.x configured, HDFS running.
- `javac` and Hadoop classpath available.

## Compile
```bash
mkdir -p build
javac -classpath "$(hadoop classpath)" -d build src/HashtagCount.java
jar -cvf hashtag-count.jar -C build .
```

## Run
```bash
hdfs dfs -mkdir -p /hashtag_analysis/input
hdfs dfs -put -f input/posts.txt /hashtag_analysis/input/
hdfs dfs -rm -r -f /hashtag_analysis/output
hadoop jar hashtag-count.jar HashtagCount /hashtag_analysis/input /hashtag_analysis/output
hdfs dfs -cat /hashtag_analysis/output/part-r-00000
```

## Pseudocode
Mapper: split each line into tokens; retain tokens beginning with `#`; lowercase; emit `(hashtag,1)`. Reducer: sum values for each hashtag and emit total.

## Expected output for supplied sample
```text
#ai 2
#bigdata 4
#hadoop 3
#machinelearning 1
#python 2
```
