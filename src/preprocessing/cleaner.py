import pandas as pd


TEXT_COLUMNS = [
    "job_title",
    "company",
    "location",
    "job_description",
    "skills",
    "experience",
    "education",
    "domain",
    "internship"
]


def clean_job_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and normalize the job dataset.
    """

    df = df.copy()

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Remove duplicate job records
    df = df.drop_duplicates()

    # Clean text columns
    for column in TEXT_COLUMNS:

        if column in df.columns:

            df[column] = (
                df[column]
                .fillna("")
                .astype(str)
                .str.strip()
            )

    # Remove rows without essential information
    df = df[
        (df["job_title"] != "") &
        (df["job_description"] != "")
    ]

    # Reset index
    df = df.reset_index(drop=True)

    return df