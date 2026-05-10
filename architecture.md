# Cloud-Native Data Lakehouse Architecture

This architecture diagram describes the flow of the Cloud Native Data Lakehouse pipeline, including ingestion, Bronze/Silver/Gold transformations, orchestration, and downstream analytics.

## Architecture Flow

```mermaid
graph LR
    A[Source Data: Structured + Semi-Structured JSON] -->|S3 Landing Zone| B[S3 Bronze Layer]
    B -->|Delta Ingest + CDC| C[S3 Silver Layer]
    C -->|Business Aggregation| D[S3 Gold Layer]
    D -->|Publish| E[Azure Synapse]
    D -->|Optional Publish| F[Redshift]
    G[Airflow Scheduler] -->|Trigger ETL| H[Python ETL Pipeline]
    H --> B
    H --> C
    H --> D
    I[Databricks Notebook] -->|Run ETL / Validate| H
    J[Users / BI Tools] -->|Query| E
    J -->|Query| F
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
    style D fill:#bfb,stroke:#333,stroke-width:2px
    style G fill:#ffd966,stroke:#333,stroke-width:2px
    style I fill:#d9d2e9,stroke:#333,stroke-width:2px
    style E fill:#8fd0d8,stroke:#333,stroke-width:2px
    style F fill:#f4cccc,stroke:#333,stroke-width:2px
```

## Components

- `Source Data` — Ingest structured and semi-structured JSON files into AWS S3.
- `S3 Bronze Layer` — Raw data is written into a Delta Lake Bronze table with ingestion timestamps and CDC metadata.
- `S3 Silver Layer` — Cleansed and normalized data is stored in a Silver Delta table after removing deleted and duplicate records.
- `S3 Gold Layer` — Aggregated, analytics-ready Gold table with business metrics.
- `Airflow Scheduler` — Orchestrates ETL runs, enforces order, and enables retry/failure handling.
- `Python ETL Pipeline` — Implements Bronze/Silver/Gold processing, incremental merge logic, and warehouse publishing.
- `Databricks Notebook` — Optional execution environment for deploying the pipeline in a managed Spark platform.
- `Azure Synapse` — Downstream warehouse for BI reporting and analytics.
- `Redshift` — Optional alternate downstream data warehouse.

## Pipeline Flow

1. `Airflow` or `Databricks` triggers the ETL pipeline.
2. The ETL pipeline reads raw JSON from `SOURCE_PATH`.
3. Bronze layer ingestion writes Delta files to `BRONZE_PATH`.
4. Silver layer transformation reads Bronze, filters records, and writes to `SILVER_PATH`.
5. Gold layer aggregation computes business metrics and writes to `GOLD_PATH`.
6. The final Gold dataset is published to Azure Synapse and optionally Redshift.
7. BI tools query the warehouse for reporting.

## Notes

- The architecture supports CDC by merging incoming records into the Bronze and Silver Delta tables.
- Delta Lake enables ACID-safe updates, schema evolution, and performant reads.
- Airflow provides scheduling, monitoring, and retry behavior.
- Databricks offers a managed execution environment with notebook-driven development.
