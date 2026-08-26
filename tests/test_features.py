from src.preprocessing.job_pipeline import prepare_job_dataset
from src.ml.feature_builder import build_job_features


def test_feature_builder():

    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    X, vocabulary = build_job_features(df)

    assert not X.empty

    assert len(vocabulary) > 0

    assert len(X) == len(df)