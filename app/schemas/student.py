from pydantic import BaseModel, Field
from typing import List, Optional


class StudentProfile(BaseModel):
    target_career: str = Field(..., min_length=2)

    skills: List[str] = []

    interests: List[str] = []

    internship_completed: bool

    internship_role: Optional[str] = None

    internship_duration: Optional[str] = None