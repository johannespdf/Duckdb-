import subprocess
from prefect import flow, task
import extract
import extract

@task(name="Extract: CSV → Bronze")
def task_extract():
    extract.extract()

@task(name="Transform: dbt silver layer")
def task_dbt_silver():
    result = subprocess.run(
        ["dbt", "run", "--select", "staging"],
        cwd="transform",
        capture_output=True,
        text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        raise Exception(result.stderr)

@task(name="Transform: dbt gold layer")
def task_dbt_gold():
    result = subprocess.run(
        ["dbt", "run", "--select", "marts"],
        cwd="transform",
        capture_output=True,
        text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        raise Exception(result.stderr)

@flow(name="Ecommerce Dataflow Pipeline")
def pipeline():
    task_extract()
    task_dbt_silver()
    task_dbt_gold()

if __name__ == "__main__":
    pipeline()