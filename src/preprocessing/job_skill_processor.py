import pandas as pd

from src.preprocessing.skill import (
    extract_skills,
    normalize_skills
)


def process_job_skills(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    extracted_skills = []

    for _, row in df.iterrows():

        description = str(
            row.get("job_description", "")
        )

        csv_skills = str(
            row.get("skills", "")
        )

        combined_text = (
            description + " " + csv_skills
        )

        skills = extract_skills(
            combined_text
        )

        skills = normalize_skills(
            skills
        )

        extracted_skills.append(
            skills
        )

    df["extracted_skills"] = extracted_skills

    return df