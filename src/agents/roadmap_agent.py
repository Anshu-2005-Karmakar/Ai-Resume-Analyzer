from src.agents.llm import CareerLLM


class RoadmapAgent:

    def __init__(self):

        self.llm = CareerLLM()

    def create_roadmap(
        self,
        target_career: str,
        student_skills: list[str],
        missing_skills: list[str],
        internship_completed: bool,
        job_market_context: str = ""
    ) -> str:

        student_skills_text = ", ".join(
            student_skills
        )

        missing_skills_text = ", ".join(
            missing_skills
        )

        internship_status = (
            "Completed"
            if internship_completed
            else "Not completed"
        )

        prompt = f"""
Create a personalized career learning
roadmap for a student.

TARGET CAREER:
{target_career}

STUDENT SKILLS:
{student_skills_text}

MISSING SKILLS:
{missing_skills_text}

INTERNSHIP:
{internship_status}

RELEVANT JOB MARKET INFORMATION:
{job_market_context}

Create a realistic roadmap for a
fresher/student.

The roadmap must contain:

1. Current readiness assessment
2. Skills the student already has
3. Skills that are missing
4. Priority order for missing skills
5. What to learn first
6. What to learn next
7. Practical projects
8. Internship preparation
9. Job preparation
10. Suggested timeline

Do not recommend learning everything
at once.

Explain WHY each important skill
should be learned.
"""

        return self.llm.generate(
            prompt
        )