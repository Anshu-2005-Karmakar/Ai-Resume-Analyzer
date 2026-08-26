from app.schemas.student import StudentProfile


def build_student_profile(
    profile: StudentProfile,
    resume_text: str
) -> dict:

    return {
        "target_career": profile.target_career,
        "skills": profile.skills,
        "interests": profile.interests,
        "internship": {
            "completed": profile.internship_completed,
            "role": profile.internship_role,
            "duration": profile.internship_duration
        },
        "resume": {
            "text_length": len(resume_text),
            "text": resume_text
        }
    }