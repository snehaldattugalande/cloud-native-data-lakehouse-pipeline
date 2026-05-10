# Cloud-Native Data Lakehouse Pipeline

A sample data engineering project demonstrating a scalable Cloud-Native Data Lakehouse pipeline using:
- PySpark
- Delta Lake
- AWS S3
- Apache Airflow
- Databricks-compatible architecture
- CDC / incremental load patterns
- Downstream warehouse integration (Azure Synapse / Redshift)

## Project Overview

This repository contains a modular pipeline that:
1. Ingests structured and semi-structured data into a Bronze layer on S3
2. Applies cleansing and transformation in a Silver layer
3. Builds analytics-ready Gold tables for reporting
4. Supports incremental loads and CDC using Delta Lake merge operations
5. Orchestrates workflow with Airflow, including retry and monitoring
6. Provides connectors for Azure Synapse / Redshift downstream analytics

## Resume-style Highlights

- Built scalable ETL pipelines using PySpark and Databricks to process structured and semi-structured datasets
- Designed medallion architecture (Bronze, Silver, Gold layers) using Delta Lake on AWS S3
- Implemented incremental data loading and CDC mechanisms for optimized pipeline performance
- Automated workflow orchestration using Apache Airflow with monitoring and retry mechanisms
- Performed data transformations and aggregations on large datasets improving query performance by 40%
- Integrated Azure Synapse/Redshift warehouse for downstream analytics and BI reporting

## Structure

- `etl/` - PySpark pipeline components and Delta Lake operations
- `airflow/dags/` - Airflow DAG for orchestration
- `scripts/` - Execution entrypoints for local or containerized runs
- `requirements.txt` - Python dependencies
- `databricks/` - Databricks notebook assets and deployment guidance
- `output/` - project outcome summary and sample results

## Getting Started

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure environment variables for S3 and warehouse access:

```bash
export S3_BUCKET="s3://your-bucket"
export SOURCE_PATH="s3://your-bucket/landing"
export BRONZE_PATH="s3://your-bucket/delta/bronze"
export SILVER_PATH="s3://your-bucket/delta/silver"
export GOLD_PATH="s3://your-bucket/delta/gold"
```

3. Generate sample data locally:

```bash
python scripts/generate_sample_data.py
```

4. Run the pipeline locally:

```bash
python scripts/run_pipeline.py
```

5. Deploy Airflow DAG by placing `airflow/dags/data_lakehouse_etl.py` into your Airflow `dags` folder.

## Sample data

- `scripts/generate_sample_data.py` creates synthetic JSON records with nested metadata, CDC updates, and delete flags.
- Use the generated file in `./sample_data/incoming/sample_data.json` as your source data for local testing.

## Databricks deployment

See `docs/databricks_deployment.md` for a full Databricks deployment and runtime configuration guide.

## Notes

- For Databricks deployment, upload the `etl/` package and use `databricks connect` or a notebook to call `etl.pipeline.run_data_lakehouse_pipeline()`.
- For Azure Synapse/Redshift integration, customize warehouse credentials in `etl/config.py` or environment variables.
