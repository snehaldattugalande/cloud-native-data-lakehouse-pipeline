# cloud-native-data-lakehouse-pipeline
Databricks, AWS S3, Delta Lake, Airflow

Raw CSV Data
      ↓
AWS S3 (Bronze)
      ↓
PySpark Transformations
      ↓
Delta Lake (Silver/Gold)
      ↓
Snowflake / Redshift
      ↓
Analytics Queries
      ↓
Airflow Orchestration
