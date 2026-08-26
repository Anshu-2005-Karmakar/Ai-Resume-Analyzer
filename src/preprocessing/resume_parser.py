import re
from pathlib import Path

from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {
    ".txt",
    ".pdf"
}


KNOWN_SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "pandas",
    "numpy",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "keras",
    "machine learning",
    "deep learning",
    "data science",
    "data analysis",
    "fastapi",
    "flask",
    "django",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "git",
    "github",
    "html",
    "css",
    "javascript",
    "react",
    "node.js",
    "mongodb",
    "postgresql",
    "mysql",
    "spark",
    "hadoop",
    "tableau",
    "power bi",
    "langchain",
    "rag"
]


def extract_text_from_txt(
    file_path: str
) -> str:

    path = Path(file_path)

    return path.read_text(
        encoding="utf-8",
        errors="ignore"
    )


def extract_text_from_pdf(
    file_path: str
) -> str:

    reader = PdfReader(
        file_path
    )

    pages = []

    for page in reader.pages:

        text = page.extract_text()

        if text:
            pages.append(text)

    return "\n".join(pages)


def extract_skills(
    text: str
) -> list[str]:

    text_lower = text.lower()

    found_skills = []

    for skill in KNOWN_SKILLS:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill.lower())
            + r"(?!\w)"
        )

        if re.search(
            pattern,
            text_lower
        ):
            found_skills.append(
                skill
            )

    return sorted(
        set(found_skills)
    )


def extract_internship(
    text: str
) -> bool:

    text_lower = text.lower()

    internship_keywords = [
        "internship",
        "intern",
        "summer intern",
        "interned",
        "worked as an intern"
    ]

    return any(
        keyword in text_lower
        for keyword
        in internship_keywords
    )


def extract_education(
    text: str
) -> list[str]:

    text_lower = text.lower()

    education_keywords = [
        "b.tech",
        "btech",
        "b.e",
        "be ",
        "bachelor",
        "m.tech",
        "mtech",
        "master",
        "b.sc",
        "bsc",
        "m.sc",
        "msc",
        "phd"
    ]

    found = []

    for keyword in education_keywords:

        if keyword in text_lower:

            found.append(
                keyword.strip()
            )

    return sorted(
        set(found)
    )


def parse_resume(
    file_path: str
) -> dict:

    path = Path(file_path)

    if not path.exists():

        raise FileNotFoundError(
            f"Resume not found: {file_path}"
        )

    extension = (
        path.suffix.lower()
    )

    if extension not in (
        SUPPORTED_EXTENSIONS
    ):

        raise ValueError(
            "Unsupported resume format. "
            "Supported formats: PDF and TXT."
        )

    # -----------------------------
    # Extract text
    # -----------------------------

    if extension == ".txt":

        text = extract_text_from_txt(
            file_path
        )

    elif extension == ".pdf":

        text = extract_text_from_pdf(
            file_path
        )

    else:

        text = ""

    # -----------------------------
    # Validate extracted text
    # -----------------------------

    if not text.strip():

        raise ValueError(
            "No readable text was found "
            "in the resume."
        )

    # -----------------------------
    # Create profile information
    # -----------------------------

    return {

        "raw_text": text,

        "skills": extract_skills(
            text
        ),

        "internship_detected":
            extract_internship(
                text
            ),

        "education":
            extract_education(
                text
            )
    }