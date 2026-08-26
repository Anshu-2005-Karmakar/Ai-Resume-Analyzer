import pandas as pd


REQUIRED_COLUMNS = [
    "job_title",
    "job_description",
    "skills",
    "domain"
]


def validate_job_dataset(df: pd.DataFrame) -> dict:
    """
    Validate the structure of the job dataset.
    """

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        return {
            "valid": False,
            "message": "Required columns are missing.",
            "missing_columns": missing_columns
        }

    return {
        "valid": True,
        "message": "Dataset is valid.",
        "missing_columns": []
    }