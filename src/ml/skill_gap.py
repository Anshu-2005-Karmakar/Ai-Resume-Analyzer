def calculate_skill_gap(
    student_skills: list[str],
    required_skills: list[str]
) -> dict:

    student = {
        skill.lower().strip()
        for skill in student_skills
    }

    required = {
        skill.lower().strip()
        for skill in required_skills
    }

    matched = sorted(
        student.intersection(required)
    )

    missing = sorted(
        required.difference(student)
    )

    extra = sorted(
        student.difference(required)
    )

    if required:

        match_percentage = (
            len(matched)
            / len(required)
        ) * 100

    else:

        match_percentage = 0

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "additional_skills": extra,
        "match_percentage": round(
            match_percentage,
            2
        )
    }