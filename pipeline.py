import os
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, current_timestamp, expr
from delta import DeltaTable
from .config import LakehouseConfig
from .utils import create_spark_session


def write_delta(df: DataFrame, path: str, partition_by: list[str] = None) -> None:
    if partition_by:
        df.write.format("delta").mode("overwrite").partitionBy(*partition_by).option("mergeSchema", "true").save(path)
    else:
        df.write.format("delta").mode("overwrite").option("mergeSchema", "true").save(path)


def merge_delta(df: DataFrame, path: str, key: str, spark) -> None:
    if DeltaTable.isDeltaTable(spark, path):
        delta_table = DeltaTable.forPath(spark, path)
        delta_table.alias("target").merge(
            source=df.alias("source"),
            condition=f"target.{key} = source.{key}",
        ).whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()
    else:
        write_delta(df, path)


def load_bronze(spark):
    raw_df = spark.read.option("multiline", True).json(LakehouseConfig.SOURCE_PATH)
    bronze_df = (
        raw_df
        .withColumn("ingestion_ts", current_timestamp())
        .withColumn("_is_deleted", expr("coalesce(is_deleted, false)"))
    )

    if DeltaTable.isDeltaTable(spark, LakehouseConfig.BRONZE_PATH):
        bronze_delta = DeltaTable.forPath(spark, LakehouseConfig.BRONZE_PATH)
        bronze_delta.alias("target").merge(
            source=bronze_df.alias("source"),
            condition=f"target.{LakehouseConfig.MERGE_KEY} = source.{LakehouseConfig.MERGE_KEY}",
        ).whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()
    else:
        write_delta(bronze_df, LakehouseConfig.BRONZE_PATH, partition_by=["ingestion_ts"])

    return bronze_df


def build_silver(spark):
    bronze = spark.read.format("delta").load(LakehouseConfig.BRONZE_PATH)

    silver = (
        bronze
        .filter(col("_is_deleted") == False)
        .dropDuplicates([LakehouseConfig.MERGE_KEY])
        .withColumn("processed_ts", current_timestamp())
    )

    if DeltaTable.isDeltaTable(spark, LakehouseConfig.SILVER_PATH):
        silver_delta = DeltaTable.forPath(spark, LakehouseConfig.SILVER_PATH)
        silver_delta.alias("target").merge(
            source=silver.alias("source"),
            condition=f"target.{LakehouseConfig.MERGE_KEY} = source.{LakehouseConfig.MERGE_KEY}",
        ).whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()
    else:
        write_delta(silver, LakehouseConfig.SILVER_PATH, partition_by=["processed_ts"])

    return silver


def build_gold(spark):
    silver = spark.read.format("delta").load(LakehouseConfig.SILVER_PATH)

    gold = (
        silver
        .groupBy("customer_id", "country")
        .agg(
            expr("count(*) as total_records"),
            expr("sum(amount) as total_amount"),
            expr("avg(amount) as avg_amount")
        )
        .withColumn("gold_loaded_ts", current_timestamp())
    )

    write_delta(gold, LakehouseConfig.GOLD_PATH)
    return gold


def publish_to_azure_synapse(df: DataFrame) -> None:
    jdbc_options = {
        "url": LakehouseConfig.AZURE_SYNAPSE_JDBC_URL,
        "dbtable": LakehouseConfig.AZURE_SYNAPSE_TABLE,
        "user": LakehouseConfig.AZURE_SYNAPSE_USER,
        "password": LakehouseConfig.AZURE_SYNAPSE_PASSWORD,
        "driver": "com.microsoft.sqlserver.jdbc.SQLServerDriver",
    }
    df.write.format("jdbc").options(**jdbc_options).mode("overwrite").save()


def publish_to_redshift(df: DataFrame) -> None:
    jdbc_options = {
        "url": LakehouseConfig.REDSHIFT_JDBC_URL,
        "dbtable": LakehouseConfig.REDSHIFT_TABLE,
        "user": LakehouseConfig.REDSHIFT_USER,
        "password": LakehouseConfig.REDSHIFT_PASSWORD,
        "driver": "com.amazon.redshift.jdbc.Driver",
    }
    df.write.format("jdbc").options(**jdbc_options).mode("overwrite").save()


def run_data_lakehouse_pipeline() -> None:
    global spark
    spark = create_spark_session()

    print("Starting Bronze load")
    load_bronze(spark)

    print("Building Silver layer")
    build_silver(spark)

    print("Building Gold layer")
    gold_df = build_gold(spark)

    print("Publishing Gold to warehouse")
    try:
        publish_to_azure_synapse(gold_df)
    except Exception as err:
        print(f"Azure Synapse publish failed: {err}")

    try:
        publish_to_redshift(gold_df)
    except Exception as err:
        print(f"Redshift publish failed: {err}")

    spark.stop()
