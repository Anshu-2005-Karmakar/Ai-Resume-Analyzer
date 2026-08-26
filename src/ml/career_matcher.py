import pandas as pd

from src.ml.feature_builder import (
    build_job_features,
    build_student_vector
)

from src.ml.knn_model import CareerKNN

from src.ml.skill_gap import calculate_skill_gap


CAREER_ALIASES = {
    "machine learning engineer": [
        "machine learning",
        "ml engineer",
        "machine learning engineer"
    ],

    "data scientist": [
        "data scientist",
        "data science",
        "junior data scientist"
    ],

    "data analyst": [
        "data analyst",
        "data analytics",
        "business intelligence analyst"
    ],

    "ai engineer": [
        "ai engineer",
        "artificial intelligence",
        "nlp engineer",
        "computer vision engineer",
        "generative ai engineer"
    ],

    "backend developer": [
        "backend developer",
        "backend engineering",
        "python developer"
    ],

    "software engineer": [
        "software engineer",
        "software development"
    ],

    "devops engineer": [
        "devops engineer",
        "devops"
    ]
}


def normalize(text: str) -> str:
    return str(text).lower().strip()


def get_career_keywords(
    target_career: str
) -> list[str]:

    target = normalize(target_career)

    if target in CAREER_ALIASES:
        return CAREER_ALIASES[target]

    return [target]


def filter_jobs_by_career(
    job_df: pd.DataFrame,
    target_career: str
) -> pd.DataFrame:

    keywords = get_career_keywords(
        target_career
    )

    def matches_career(row):

        title = normalize(
            row["job_title"]
        )

        domain = normalize(
            row["domain"]
        )

        for keyword in keywords:

            keyword = normalize(keyword)

            if keyword in title:
                return True

            if keyword in domain:
                return True

        return False

    mask = job_df.apply(
        matches_career,
        axis=1
    )

    return job_df[
        mask
    ].reset_index(drop=True)


def calculate_internship_bonus(
    internship_completed: bool,
    internship_preference: str
) -> float:

    if not internship_completed:
        return 0

    preference = normalize(
        internship_preference
    )

    if preference == "preferred":
        return 5

    if preference == "required":
        return 10

    return 2


def analyze_career(
    job_df: pd.DataFrame,
    student_skills: list[str],
    target_career: str,
    internship_completed: bool = False
) -> dict:

    # --------------------------------
    # 1. Find jobs related to career
    # --------------------------------

    career_jobs = filter_jobs_by_career(
        job_df,
        target_career
    )

    if career_jobs.empty:

        return {
            "target_career": target_career,
            "status": "No matching jobs found",
            "matches": []
        }

    # --------------------------------
    # 2. Build feature matrix
    # --------------------------------

    X, vocabulary = build_job_features(
        career_jobs
    )

    # --------------------------------
    # 3. Convert student to vector
    # --------------------------------

    student_vector = build_student_vector(
        student_skills,
        vocabulary
    )

    # --------------------------------
    # 4. KNN
    # --------------------------------

    number_of_jobs = len(career_jobs)

    knn = CareerKNN(
        n_neighbors=min(
            5,
            number_of_jobs
        )
    )

    knn.train(
        X,
        career_jobs
    )

    similar_jobs = knn.find_similar_jobs(
        student_vector
    )

    # --------------------------------
    # 5. Calculate skill gaps
    # --------------------------------

    skill_gap_results = []

    for _, job in career_jobs.iterrows():

        gap = calculate_skill_gap(
            student_skills,
            job["extracted_skills"]
        )

        skill_gap_results.append({
            "job_title": job["job_title"],
            "company": job.get(
                "company",
                ""
            ),
            "domain": job["domain"],
            "skill_gap": gap
        })

    # --------------------------------
    # 6. Best skill match
    # --------------------------------

    best_gap = max(
        skill_gap_results,
        key=lambda x:
        x["skill_gap"]["match_percentage"]
    )

    # --------------------------------
    # 7. Internship bonus
    # --------------------------------

    internship_bonus = 0

    for _, job in career_jobs.iterrows():

        internship_bonus = max(
            internship_bonus,
            calculate_internship_bonus(
                internship_completed,
                job.get(
                    "internship",
                    "Not Required"
                )
            )
        )

    # --------------------------------
    # 8. Final score
    # --------------------------------

    skill_score = (
        best_gap["skill_gap"]
        ["match_percentage"]
    )

    final_score = min(
        100,
        round(
            skill_score +
            internship_bonus,
            2
        )
    )

    return {
        "target_career": target_career,

        "status": "Analysis completed",

        "career_match_score": final_score,

        "internship_bonus": internship_bonus,

        "best_skill_match": best_gap,

        "similar_jobs": similar_jobs,

        "all_skill_gaps": skill_gap_results
    }
def create_ml_analysis(
    job_df: pd.DataFrame,
    student_skills: list[str],
    target_career: str,
    internship_completed: bool = False
) -> dict:

    result = analyze_career(
        job_df=job_df,
        student_skills=student_skills,
        target_career=target_career,
        internship_completed=internship_completed
    )

    if result["status"] != "Analysis completed":

        return {
            "status": "ML analysis failed",
            "target_career": target_career,
            "career_match_score": 0,
            "similar_jobs": [],
            "skill_gap": {}
        }

    best_match = result[
        "best_skill_match"
    ]

    return {
        "status": "ML analysis completed",

        "target_career": target_career,

        "career_match_score":
            result[
                "career_match_score"
            ],

        "internship_bonus":
            result[
                "internship_bonus"
            ],

        "best_matching_job":
            best_match[
                "job_title"
            ],

        "skill_match_percentage":
            best_match[
                "skill_gap"
            ][
                "match_percentage"
            ],

        "matched_skills":
            best_match[
                "skill_gap"
            ][
                "matched_skills"
            ],

        "missing_skills":
            best_match[
                "skill_gap"
            ][
                "missing_skills"
            ],

        "similar_jobs":
            result[
                "similar_jobs"
            ],

        "all_skill_gaps":
            result[
                "all_skill_gaps"
            ]
    }