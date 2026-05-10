# Databricks Deployment Guide

This guide explains how to deploy the Cloud-Native Data Lakehouse pipeline to Databricks.

## 1. Package the ETL module

Create a Python wheel or source package from the repository so Databricks can import `etl.pipeline`.

```bash
python -m pip install --upgrade build
python -m build
```

Upload the generated wheel or source archive to Databricks Workspace or DBFS.

## 2. Configure cluster libraries

On your Databricks cluster, install the following libraries:

- `pyspark` (Databricks runtime already includes Spark)
- `delta-spark`
- `boto3`
- `azure-identity`
- `azure-storage-blob`

If using DBFS, attach the uploaded wheel via the UI or `%pip install /dbfs/path/to/package.whl` in a notebook.

## 3. Set environment variables

Set the following Databricks cluster environment variables or notebook-scoped variables:

- `SOURCE_PATH` — e.g. `s3://your-bucket/landing`
- `BRONZE_PATH` — e.g. `s3://your-bucket/delta/bronze`
- `SILVER_PATH` — e.g. `s3://your-bucket/delta/silver`
- `GOLD_PATH` — e.g. `s3://your-bucket/delta/gold`
- `MERGE_KEY` — `record_id`
- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `AWS_REGION`
- `AZURE_SYNAPSE_JDBC_URL`
- `AZURE_SYNAPSE_USER`
- `AZURE_SYNAPSE_PASSWORD`
- `AZURE_SYNAPSE_TABLE`
- `REDSHIFT_JDBC_URL`
- `REDSHIFT_USER`
- `REDSHIFT_PASSWORD`
- `REDSHIFT_TABLE`

## 4. Run the pipeline in a Databricks notebook

Create a Databricks notebook cell:

```python
import os

os.environ["SOURCE_PATH"] = "s3://your-bucket/landing"
os.environ["BRONZE_PATH"] = "s3://your-bucket/delta/bronze"
os.environ["SILVER_PATH"] = "s3://your-bucket/delta/silver"
os.environ["GOLD_PATH"] = "s3://your-bucket/delta/gold"

from etl.pipeline import run_data_lakehouse_pipeline

run_data_lakehouse_pipeline()
```

## 5. Load sample data in Databricks

If you want to generate synthetic test data before running the pipeline, use the sample data script locally and upload the JSON file to S3, or upload it directly to DBFS.

```bash
python scripts/generate_sample_data.py
```

## 6. Monitoring and debugging

- Use the Databricks job execution UI to monitor task status.
- Check Spark event logs for long-running transforms.
- Validate Delta tables with `spark.read.format("delta").load(path)`.

## 7. Next steps

- Convert this repository into a Databricks job for scheduled orchestration.
- Add parameterized notebook workflows using Databricks Jobs API.
- Integrate Unity Catalog or Databricks SQL for secure downstream BI access.
