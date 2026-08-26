from pathlib import Path

from src.preprocessing.loader import load_csv
from src.preprocessing.validator import validate_job_dataset
from src.preprocessing.cleaner import clean_job_dataset


DATASET_PATH = Path(__file__).resolve().parents[2] / "data" / "raw" / "dataset.csv"


def main():

    print("\nLoading dataset...")

    df = load_csv(DATASET_PATH)

    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")

    print("\nValidating dataset...")

    validation = validate_job_dataset(df)

    print(validation)

    if not validation["valid"]:
        return

    print("\nCleaning dataset...")

    cleaned_df = clean_job_dataset(df)

    print(f"Clean rows: {len(cleaned_df)}")

    print("\nJob titles:")

    for title in cleaned_df["job_title"].head(10):
        print("-", title)


if __name__ == "__main__":
    main()