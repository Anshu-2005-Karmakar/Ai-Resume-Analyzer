def create_career_report(
    pipeline_result: dict
) -> dict:

    student_profile = (
        pipeline_result[
            "student_profile"
        ]
    )

    ml_analysis = (
        pipeline_result[
            "ml_analysis"
        ]
    )

    agent_analysis = (
        pipeline_result[
            "agent_analysis"
        ]
    )

    skill_analysis = (
        agent_analysis[
            "skill_analysis"
        ]
    )

    roadmap = (
        agent_analysis[
            "learning_roadmap"
        ]
    )

    return {

        "career": (
            student_profile[
                "target_career"
            ]
        ),

        "skills": (
            student_profile[
                "skills"
            ]
        ),

        "education": (
            student_profile[
                "education"
            ]
        ),

        "internship_completed": (
            student_profile[
                "internship_completed"
            ]
        ),

        "career_match_score": (
            ml_analysis.get(
                "career_match_score",
                0
            )
        ),

        "best_matching_job": (
            ml_analysis.get(
                "best_matching_job"
            )
        ),

        "skill_match_percentage": (
            ml_analysis.get(
                "skill_match_percentage",
                0
            )
        ),

        "matched_skills": (
            skill_analysis.get(
                "matched_skills",
                []
            )
        ),

        "missing_skills": (
            skill_analysis.get(
                "missing_skills",
                []
            )
        ),

        "market_skills": (
            skill_analysis.get(
                "market_skills",
                []
            )
        ),

        "similar_jobs": (
            ml_analysis.get(
                "similar_jobs",
                []
            )
        ),

        "learning_roadmap": roadmap
    }