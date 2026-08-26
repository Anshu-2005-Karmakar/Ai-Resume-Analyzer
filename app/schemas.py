from pydantic import BaseModel
from pydantic import EmailStr

class CareerAnalysisResponse(BaseModel):

    career: str

    skills: list[str]

    education: list[str]

    internship_completed: bool

    career_match_score: float

    best_matching_job: str | None = None

    skill_match_percentage: float

    matched_skills: list[str]

    missing_skills: list[str]

    market_skills: list[str]

    similar_jobs: list

    learning_roadmap: str



class RegisterRequest(BaseModel):

    name: str

    email: EmailStr

    password: str


class LoginRequest(BaseModel):

    email: EmailStr

    password: str


class TokenResponse(BaseModel):

    access_token: str

    token_type: str