from src.preprocessing.loader import load_csv
from src.preprocessing.validator import validate_job_dataset
from src.preprocessing.cleaner import clean_job_dataset


DATASET_PATH = "data/raw/dataset.csv"


def test_dataset_pipeline():

    # Load
    df = load_csv(DATASET_PATH)

    assert not df.empty

    # Validate
    validation = validate_job_dataset(df)

    assert validation["valid"] is True

    # Clean
    cleaned_df = clean_job_dataset(df)

    assert not cleaned_df.empty
    assert "job_title" in cleaned_df.columns
    assert "skills" in cleaned_df.columns
    assert "domain" in cleaned_df.columns