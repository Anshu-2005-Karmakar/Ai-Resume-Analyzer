import pandas as pd
from pathlib import Path


def load_csv(file_path: str) -> pd.DataFrame:
    """
    Load a CSV file into a Pandas DataFrame.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    if path.suffix.lower() != ".csv":
        raise ValueError(
            "Only CSV files are supported."
        )

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError(
            "The CSV file is empty."
        )

    return df