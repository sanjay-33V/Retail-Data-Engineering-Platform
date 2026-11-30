
from datetime import datetime

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

PROJECT_DIR = "/home/sanju/Retail-Data-Engineering-Platform"
PYTHON = f"{PROJECT_DIR}/.venv/bin/python"

with DAG(
    dag_id="retail_data_pipeline",
    description="End-to-end retail data engineering pipeline",
    start_date=datetime(2026, 11, 26),
    schedule=None,
    catchup=False,
    tags=["retail", "data-engineering"],
) as dag:

    bronze_ingestion = BashOperator(
        task_id="bronze_ingestion",
        bash_command=f"cd {PROJECT_DIR} && {PYTHON} ingestion/bronze_ingestion.py",
    )

    bronze_to_silver = BashOperator(
        task_id="bronze_to_silver",
        bash_command=f"cd {PROJECT_DIR} && {PYTHON} transformations/bronze_to_silver.py",
    )

    silver_to_gold = BashOperator(
        task_id="silver_to_gold",
        bash_command=f"cd {PROJECT_DIR} && {PYTHON} transformations/silver_to_gold.py",
    )

    gold_to_postgres = BashOperator(
        task_id="gold_to_postgres",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"export RETAIL_DB_PASSWORD=\"$RETAIL_DB_PASSWORD\" && "
            f"{PYTHON} transformations/gold_to_postgres.py"
        ),
        env={"RETAIL_DB_PASSWORD": "{{ conn.retail_postgres.password }}"},
    )

    bronze_ingestion >> bronze_to_silver >> silver_to_gold >> gold_to_postgres
