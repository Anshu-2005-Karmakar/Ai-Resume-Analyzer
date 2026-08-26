from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.ml.feature_builder import (
    build_job_features,
    build_student_vector
)

from src.ml.knn_model import CareerKNN


df = prepare_job_dataset(
    "data/raw/dataset.csv"
)

X, vocabulary = build_job_features(df)


student_skills = [
    "python",
    "pandas",
    "numpy",
    "sql",
    "scikit-learn"
]


student_vector = build_student_vector(
    student_skills,
    vocabulary
)


knn = CareerKNN(
    n_neighbors=5
)

knn.train(
    X,
    df
)


results = knn.find_similar_jobs(
    student_vector
)


print("\n===== SIMILAR JOBS =====\n")

for result in results:

    print(
        f"{result['job_title']} "
        f"| {result['domain']} "
        f"| {result['similarity_score']}%"
    )