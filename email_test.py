
from datetime import datetime, timedelta

from airflow.sdk import DAG, Variable
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.smtp.notifications.smtp import SmtpNotifier


default_args = {
    "retries": 2,
    "retry_delay": timedelta(minutes=1),
    "on_failure_callback": SmtpNotifier(
        smtp_conn_id="smtp_default",
        from_email="chasepen08@gmail.com",
        to=Variable.get("ALERT_EMAIL"),
        subject="Airflow Email Test - Failure",
        html_content="Airflow successfully detected a test failure.",
    ),
}


def deliberately_fail():
    raise ValueError("EMAIL TEST: This failure is intentional.")


with DAG(
    dag_id="email_notification_test",
    start_date=datetime(2026, 12, 11),
    schedule=None,
    catchup=False,
    default_args=default_args,
) as dag:

    test_failure = PythonOperator(
        task_id="deliberate_failure",
        python_callable=deliberately_fail,
    )
