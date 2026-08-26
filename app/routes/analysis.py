from fastapi import APIRouter, HTTPException
from app.schemas.student import StudentProfile
from app.services.profile_builder import build_student_profile


router = APIRouter(
    prefix="/analysis",
    tags=["Career Analysis"]
)


@router.post("/profile")
def create_profile(
    profile: StudentProfile
):

    if profile.internship_completed:
        if not profile.internship_role:
            raise HTTPException(
                status_code=400,
                detail="Internship role is required when internship is completed."
            )

    student_profile = build_student_profile(
        profile=profile,
        resume_text=""
    )

    return {
        "message": "Student profile created successfully",
        "profile": student_profile
    }