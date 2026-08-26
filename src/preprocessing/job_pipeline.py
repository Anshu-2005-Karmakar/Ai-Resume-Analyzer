from src.preprocessing.loader import load_csv
from src.preprocessing.validator import validate_job_dataset
from src.preprocessing.cleaner import clean_job_dataset
from src.preprocessing.job_skill_processor import process_job_skills


def prepare_job_dataset(file_path: str):

    # 1. Load
    df = load_csv(file_path)

    # 2. Validate
    validation = validate_job_dataset(df)

    if not validation["valid"]:

        raise ValueError(
            f"Invalid dataset: "
            f"{validation['missing_columns']}"
        )

    # 3. Clean
    df = clean_job_dataset(df)

    # 4. Extract / normalize skills
    df = process_job_skills(df)

    return df