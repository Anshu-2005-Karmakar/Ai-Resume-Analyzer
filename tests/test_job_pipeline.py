from src.preprocessing.job_pipeline import prepare_job_dataset


def test_job_pipeline():

    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    assert not df.empty

    assert "job_title" in df.columns

    assert "extracted_skills" in df.columns

    assert len(df["extracted_skills"]) > 0