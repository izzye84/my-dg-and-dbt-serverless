from pathlib import Path

from dagster_dbt import DbtCliResource, DbtProject

import dagster as dg

my_dbt_project = DbtProject(
    project_dir=Path(__file__).joinpath("..", "..","..","..", "dbt").resolve(),
    packaged_project_dir=Path(__file__).joinpath("..", "..", "dbt-project").resolve(),
)
my_dbt_project.prepare_if_dev()


dbt_resource = DbtCliResource(project_dir=my_dbt_project)


@dg.definitions
def resources():
    return dg.Definitions(
        resources={
            "dbt": dbt_resource,
        }
    )