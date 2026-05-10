from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from etl.pipeline import run_data_lakehouse_pipeline


def execute_pipeline():
    run_data_lakehouse_pipeline()


default_args = {
    "owner": "data-engineering",
    "depends_on_past": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": False,
    "email_on_retry": False,
}

with DAG(
    dag_id="cloud_native_datalakehouse_pipeline",
    default_args=default_args,
    description="Bronze/Silver/Gold ETL pipeline with Delta Lake and Airflow",
    schedule_interval="@daily",
    start_date=datetime(2025, 1, 1),
    catchup=False,
    max_active_runs=1,
    tags=["lakehouse", "delta", "airflow", "databricks"],
) as dag:

    run_etl = PythonOperator(
        task_id="run_data_lakehouse_pipeline",
        python_callable=execute_pipeline,
    )

    run_etl
