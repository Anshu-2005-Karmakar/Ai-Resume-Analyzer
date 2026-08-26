import re


INTERNSHIP_KEYWORDS = [
    "intern",
    "internship",
    "trainee",
]


def extract_internship(text: str) -> dict:

    text_lower = text.lower()

    internship_found = any(
        keyword in text_lower
        for keyword in INTERNSHIP_KEYWORDS
    )

    if not internship_found:
        return {
            "completed": False,
            "role": None,
            "duration": None
        }

    role = extract_internship_role(text)
    duration = extract_internship_duration(text)

    return {
        "completed": True,
        "role": role,
        "duration": duration
    }


def extract_internship_role(text: str):

    patterns = [
        r"([A-Za-z /&-]+)\s+Intern",
        r"Intern\s*[-:]\s*([A-Za-z /&-]+)",
        r"Internship\s*[-:]\s*([A-Za-z /&-]+)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:
            return match.group(1).strip()

    return None


def extract_internship_duration(text: str):

    patterns = [
        r"(\d+)\s*(month|months)",
        r"(\d+)\s*(week|weeks)",
        r"(\d+)\s*(year|years)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:
            return f"{match.group(1)} {match.group(2)}"

    return None