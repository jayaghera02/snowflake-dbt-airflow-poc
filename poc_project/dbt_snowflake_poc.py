from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "data-engineering",
    "retries": 1,
}

with DAG(
    dag_id="dbt_snowflake_poc",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,   # manual trigger for PoC
    catchup=False,
    tags=["dbt", "snowflake", "poc"],
) as dag:

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command="dbt run",
        cwd="/usr/local/airflow/dbt"
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="dbt test",
        cwd="/usr/local/airflow/dbt"
    )

    dbt_run >> dbt_test
