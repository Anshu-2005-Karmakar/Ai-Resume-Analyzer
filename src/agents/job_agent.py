from src.rag.retriever import (
    JobRetriever
)


class JobAgent:

    def __init__(self):

        self.retriever = JobRetriever()

    def analyze(
        self,
        target_career: str,
        student_skills: list[str]
    ) -> dict:

        skills_text = ", ".join(
            student_skills
        )

        query = f"""
Target Career:
{target_career}

Student Skills:
{skills_text}

Find job descriptions and market
requirements relevant to this career.

Focus on:

- Required technical skills
- Preferred skills
- Experience requirements
- Internship expectations
- Education requirements
- Job responsibilities
"""

        results = self.retriever.retrieve(
            query=query,
            top_k=5
        )

        return results