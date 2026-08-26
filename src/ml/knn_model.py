import pandas as pd
from sklearn.neighbors import NearestNeighbors


class CareerKNN:

    def __init__(self, n_neighbors: int = 5):

        self.n_neighbors = n_neighbors
        self.model = None
        self.job_data = None

    def train(
        self,
        X: pd.DataFrame,
        job_data: pd.DataFrame
    ):

        if X.empty:
            raise ValueError(
                "Training feature matrix is empty."
            )

        if len(X) < self.n_neighbors:
            self.n_neighbors = len(X)

        self.model = NearestNeighbors(
            n_neighbors=self.n_neighbors,
            metric="cosine"
        )

        self.model.fit(X)

        self.job_data = job_data.reset_index(
            drop=True
        )

    def find_similar_jobs(
        self,
        student_vector: list[int]
    ):

        if self.model is None:
            raise ValueError(
                "KNN model has not been trained."
            )

        distances, indices = self.model.kneighbors(
            [student_vector]
        )

        results = []

        for distance, index in zip(
            distances[0],
            indices[0]
        ):

            job = self.job_data.iloc[index]

            similarity = 1 - distance

            results.append({
                "job_title": job["job_title"],
                "company": job.get(
                    "company",
                    ""
                ),
                "domain": job["domain"],
                "similarity_score": round(
                    float(similarity) * 100,
                    2
                ),
                "skills": job[
                    "extracted_skills"
                ]
            })

        return results