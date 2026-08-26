from src.preprocessing.student_profile import (
    create_student_profile
)

from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.ml.career_matcher import (
    create_ml_analysis
)

from src.agents.orchestrastor import (
    CareerOrchestrator
)
from src.career_report import (
    create_career_report
)


def analyze_career(
    resume_path: str,
    dataset_path: str,
    target_career: str,
    internship_completed: bool
) -> dict:

    # =====================================
    # STEP 1
    # Create student profile
    # =====================================

    student_profile = create_student_profile(
        resume_path=resume_path,

        target_career=target_career,

        internship_completed=
            internship_completed
    )

    # =====================================
    # STEP 2
    # Load job dataset
    # =====================================

    job_df = prepare_job_dataset(
        dataset_path
    )

    # =====================================
    # STEP 3
    # ML Career Analysis
    # =====================================

    ml_analysis = create_ml_analysis(

        job_df=job_df,

        student_skills=
            student_profile[
                "skills"
            ],

        target_career=
            target_career,

        internship_completed=
            internship_completed
    )

    # =====================================
    # STEP 4
    # Agentic RAG
    # =====================================

    orchestrator = (
        CareerOrchestrator()
    )

    agent_result = (
        orchestrator.analyze_student(

            target_career=
                target_career,

            student_skills=
                student_profile[
                    "skills"
                ],

            internship_completed=
                internship_completed,

            ml_analysis=
                ml_analysis
        )
    )

    # =====================================
    # STEP 5
    # Final result
    # =====================================

    pipeline_result = {

    "student_profile":
        student_profile,

    "ml_analysis":
        ml_analysis,

    "agent_analysis":
        agent_result
}

    return create_career_report(
    pipeline_result
)