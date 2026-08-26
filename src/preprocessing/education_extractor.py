import re


EDUCATION_KEYWORDS = [
    "b.tech",
    "btech",
    "b.e",
    "be",
    "b.sc",
    "bsc",
    "m.tech",
    "mtech",
    "m.sc",
    "msc",
    "bachelor",
    "master",
    "computer science",
    "data science"
]


def extract_education(text: str) -> list[str]:

    text_lower = text.lower()

    found = []

    for keyword in EDUCATION_KEYWORDS:

        if keyword in text_lower:
            found.append(keyword)

    return sorted(set(found))