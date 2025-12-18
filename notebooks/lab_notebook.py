
# Databricks Notebook Example
# Command 1
df = spark.read.format("csv").option("header", True).load("s3://path")
display(df)

# Command 2
df.write.format("delta").save("/mnt/delta/table")
