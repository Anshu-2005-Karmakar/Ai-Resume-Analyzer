import re


def extract_projects(text: str) -> list[str]:

    projects = []

    pattern = r"(?i)projects?\s*:?\s*(.*?)(?=\n\s*[A-Z][A-Za-z ]{2,30}\s*:|\Z)"

    matches = re.findall(
        pattern,
        text,
        re.DOTALL
    )

    for match in matches:

        lines = match.split("\n")

        for line in lines:

            line = line.strip()

            if len(line) > 5:
                projects.append(line)

    return projects[:10]