from src.career_pipeline import (
    analyze_career
)


def test_career_pipeline():

    result = analyze_career(

        resume_path=
            "data/uploads/sample_resume.pdf",

        dataset_path=
            "data/raw/dataset.csv",

        target_career=
            "Machine Learning Engineer",

        internship_completed=
            True
    )

    # ==============================
    # Student profile
    # ==============================

    assert "career" in result

    assert (
        result["career"]
        == "Machine Learning Engineer"
    )

    assert "skills" in result

    assert isinstance(
        result["skills"],
        list
    )

    # ==============================
    # ML
    # ==============================

    assert "career_match_score" in result

    assert "missing_skills" in result

    assert "matched_skills" in result

    # ==============================
    # Internship
    # ==============================

    assert (
        result[
            "internship_completed"
        ]
        is True
    )

    # ==============================
    # Roadmap
    # ==============================

    assert "learning_roadmap" in result

    assert result[
        "learning_roadmap"
    ]