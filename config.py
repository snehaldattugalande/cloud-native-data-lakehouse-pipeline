import os

class LakehouseConfig:
    # AWS & S3 paths
    SOURCE_PATH = os.getenv("SOURCE_PATH", "s3://<your-bucket>/landing")
    BRONZE_PATH = os.getenv("BRONZE_PATH", "s3://<your-bucket>/delta/bronze")
    SILVER_PATH = os.getenv("SILVER_PATH", "s3://<your-bucket>/delta/silver")
    GOLD_PATH = os.getenv("GOLD_PATH", "s3://<your-bucket>/delta/gold")

    # Delta merge key for CDC
    MERGE_KEY = os.getenv("MERGE_KEY", "record_id")

    # Optional warehouse integration targets
    AZURE_SYNAPSE_JDBC_URL = os.getenv(
        "AZURE_SYNAPSE_JDBC_URL",
        "jdbc:sqlserver://<your-synapse-server>.database.windows.net:1433;database=<your-database>;encrypt=true;trustServerCertificate=false;hostNameInCertificate=*.database.windows.net;loginTimeout=30;"
    )
    AZURE_SYNAPSE_USER = os.getenv("AZURE_SYNAPSE_USER", "YOUR_USER")
    AZURE_SYNAPSE_PASSWORD = os.getenv("AZURE_SYNAPSE_PASSWORD", "YOUR_PASSWORD")
    AZURE_SYNAPSE_TABLE = os.getenv("AZURE_SYNAPSE_TABLE", "gold_table")

    REDSHIFT_JDBC_URL = os.getenv("REDSHIFT_JDBC_URL", "jdbc:redshift://<host>:5439/<database>")
    REDSHIFT_USER = os.getenv("REDSHIFT_USER", "YOUR_USER")
    REDSHIFT_PASSWORD = os.getenv("REDSHIFT_PASSWORD", "YOUR_PASSWORD")
    REDSHIFT_TABLE = os.getenv("REDSHIFT_TABLE", "gold_table")

    AWS_S3_ENDPOINT = os.getenv("AWS_S3_ENDPOINT", "")
    AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
