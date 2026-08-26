from src.preprocessing.resume_parser import (
    parse_resume
)


def create_student_profile(
    resume_path: str,
    target_career: str,
    internship_completed: bool | None = None
) -> dict:

    resume_data = parse_resume(
        resume_path
    )

    # If user explicitly tells us
    # whether they completed internship,
    # use that value.
    #
    # Otherwise use what was detected
    # from the resume.

    if internship_completed is None:

        internship_completed = (
            resume_data[
                "internship_detected"
            ]
        )

    return {

        "target_career":
            target_career,

        "skills":
            resume_data[
                "skills"
            ],

        "education":
            resume_data[
                "education"
            ],

        "internship_completed":
            internship_completed,

        "resume_text":
            resume_data[
                "raw_text"
            ]
    }