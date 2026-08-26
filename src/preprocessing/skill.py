import re


SKILLS = {
    # Programming
    "python",
    "java",
    "c++",
    "javascript",
    "typescript",

    # Data
    "pandas",
    "numpy",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "excel",

    # Machine Learning / AI
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "data analysis",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "keras",
    "nlp",
    "computer vision",
    "transformers",

    # Backend
    "fastapi",
    "flask",
    "django",
    "rest api",
    "rest apis",

    # Cloud / DevOps
    "aws",
    "azure",
    "gcp",
    "docker",
    "kubernetes",
    "ci/cd",
    "linux",

    # Data Engineering
    "spark",
    "hadoop",
    "data engineering",

    # Tools
    "git",
    "github",
    "mlflow",

    # BI
    "power bi",
    "tableau",

    # GenAI
    "langchain",
    "langgraph",
    "rag",
    "llm",
    "vector database",
}


def normalize_text(text: str) -> str:
    return text.lower()

def normalize_skills(skills: list[str]) -> list[str]:
    """
    Normalize a list of skills into a consistent format.
    """

    normalized = []

    for skill in skills:

        skill = skill.strip().lower()

        if skill and skill not in normalized:
            normalized.append(skill)

    return sorted(normalized)

def extract_skills(text: str) -> list[str]:

    text = normalize_text(text)

    found_skills = []

    for skill in SKILLS:

        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(found_skills)