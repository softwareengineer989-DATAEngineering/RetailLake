from pyspark.sql import SparkSession


def get_spark():

    spark = (
        SparkSession.builder
        .appName("RetailLake")
        .master("local[*]")
        .config(
            "spark.sql.shuffle.partitions",
            "8"
        )
        .getOrCreate()
    )

    return spark