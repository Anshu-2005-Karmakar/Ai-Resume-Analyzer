from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.ml.career_matcher import (
    create_ml_analysis
)

from src.agents.orchestrastor import (
    CareerOrchestrator
)


def test_complete_pipeline():

    # =================================
    # 1. Load Job Dataset
    # =================================

    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    # =================================
    # 2. Student Profile
    # =================================

    student_skills = [
        "python",
        "pandas",
        "numpy",
        "sql",
        "scikit-learn"
    ]

    target_career = (
        "Machine Learning Engineer"
    )

    internship_completed = True

    # =================================
    # 3. ML Analysis
    # =================================

    ml_result = create_ml_analysis(
        job_df=df,

        student_skills=
            student_skills,

        target_career=
            target_career,

        internship_completed=
            internship_completed
    )

    # =================================
    # 4. Agentic RAG
    # =================================

    orchestrator = (
        CareerOrchestrator()
    )

    result = (
        orchestrator.analyze_student(

            target_career=
                target_career,

            student_skills=
                student_skills,

            internship_completed=
                internship_completed,

            ml_analysis=
                ml_result
        )
    )

    # =================================
    # Assertions
    # =================================

    assert result[
        "target_career"
    ] == target_career

    assert "ml_analysis" in result

    assert "job_market" in result

    assert "skill_analysis" in result

    assert "learning_roadmap" in result