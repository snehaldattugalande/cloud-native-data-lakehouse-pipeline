# Databricks Assets

This folder contains Databricks-specific assets for running the Cloud Native Data Lakehouse pipeline.

## Included

- `notebooks/Cloud_Native_Lakehouse_Deployment.ipynb`
  - A Databricks-compatible notebook that sets environment variables, runs the ETL pipeline, and validates Delta Lake layers.

## Usage

1. Upload the notebook to your Databricks workspace.
2. Attach it to a cluster with the required libraries installed.
3. Configure environment variables or Databricks secrets for AWS and warehouse credentials.
4. Execute the notebook cells in order.
