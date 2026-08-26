from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.ml.career_matcher import (
    analyze_career
)


def test_career_analysis():

    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    student_skills = [
        "python",
        "pandas",
        "numpy",
        "sql",
        "scikit-learn"
    ]

    result = analyze_career(
        job_df=df,
        student_skills=student_skills,
        target_career="Machine Learning Engineer",
        internship_completed=True
    )

    assert result["status"] == (
        "Analysis completed"
    )

    assert (
        result["career_match_score"] >= 0
    )

    assert (
        len(result["similar_jobs"]) > 0
    )

    assert (
        "skill_gap"
        in result["best_skill_match"]
    )