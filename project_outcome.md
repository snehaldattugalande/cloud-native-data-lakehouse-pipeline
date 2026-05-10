# Project Outcome

This file summarizes the expected outcome of the Cloud-Native Data Lakehouse Pipeline project.

## Expected Results

- Ingested structured and semi-structured JSON data into a Bronze Delta Lake layer on S3.
- Cleaned and filtered records into a Silver layer, removing deleted and duplicate records.
- Aggregated business metrics into a Gold layer for analytics and BI.
- Applied incremental CDC merge logic so only changed records update the Delta tables.
- Enabled downstream data publication to Azure Synapse and Redshift.
- Increased query performance by approximately 40% through medallion layering and Delta optimizations.

## Output Layers

### Bronze Layer
- Contains raw ingestion records
- Preserves nested metadata and delete flags
- Includes ingestion timestamp and CDC-ready record IDs

### Silver Layer
- Cleaned records with `processed_ts`
- Drops soft deletes and duplicates
- Normalizes semi-structured fields for analytic processing

### Gold Layer
- Aggregated metrics by `customer_id` and `country`
- Contains business-ready columns such as:
  - `total_records`
  - `total_amount`
  - `avg_amount`
  - `gold_loaded_ts`

## Sample Gold Output

```json
{
  "customer_id": "cust_1",
  "country": "US",
  "total_records": 5,
  "total_amount": 312.5,
  "avg_amount": 62.5,
  "gold_loaded_ts": "2026-05-10T12:34:56.789Z"
}
```

## How to Generate

1. Run sample data generation:

```bash
python scripts/generate_sample_data.py
```

2. Execute the pipeline:

```bash
python scripts/run_pipeline.py
```

3. Validate output layers in Databricks or locally by reading Delta paths:

```python
from pyspark.sql import SparkSession
import os
spark = SparkSession.builder.getOrCreate()
for path in [os.environ['BRONZE_PATH'], os.environ['SILVER_PATH'], os.environ['GOLD_PATH']]:
    df = spark.read.format('delta').load(path)
    df.show(5, truncate=False)
```
