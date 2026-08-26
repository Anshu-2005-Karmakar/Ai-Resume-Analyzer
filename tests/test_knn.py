from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.ml.feature_builder import (
    build_job_features,
    build_student_vector
)

from src.ml.knn_model import CareerKNN


def test_knn_model():

    # Load and process jobs
    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    # Create job feature matrix
    X, vocabulary = build_job_features(df)

    # Example student skills
    student_skills = [
        "python",
        "pandas",
        "numpy",
        "sql",
        "scikit-learn"
    ]

    # Convert student into same feature space
    student_vector = build_student_vector(
        student_skills,
        vocabulary
    )

    # Train KNN
    knn = CareerKNN(
        n_neighbors=5
    )

    knn.train(
        X,
        df
    )

    # Find similar jobs
    results = knn.find_similar_jobs(
        student_vector
    )

    assert len(results) > 0

    assert "job_title" in results[0]

    assert "similarity_score" in results[0]