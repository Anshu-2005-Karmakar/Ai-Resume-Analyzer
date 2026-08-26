from src.preprocessing.skill import extract_skills
from src.preprocessing.experience_extractor import extract_internship
from src.preprocessing.education_extractor import extract_education
from src.preprocessing.project_extractor import extract_projects


def analyze_resume(resume_text: str) -> dict:

    skills = extract_skills(resume_text)

    internship = extract_internship(resume_text)

    education = extract_education(resume_text)

    projects = extract_projects(resume_text)

    return {
        "skills": skills,
        "internship": internship,
        "education": education,
        "projects": projects,
        "resume_text_length": len(resume_text)
    }