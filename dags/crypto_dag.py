from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Add the scripts folder to the system path so we can import them
sys.path.append('/opt/airflow/scripts')

# Import your functions
from extract import extract_data
from load import load_data

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    'crypto_etl_pipeline',
    default_args=default_args,
    description='A simple Crypto ETL pipeline',
    schedule_interval=timedelta(minutes=10),  # Run every 10 minutes
    start_date=datetime(2023, 1, 1),
    catchup=False,
) as dag:

    # Task 1: Extract
    t1 = PythonOperator(
        task_id='extract_task',
        python_callable=extract_data
    )

    # Task 2: Load
    t2 = PythonOperator(
        task_id='load_task',
        python_callable=load_data
    )

    # Define the order
    t1 >> t2