import pandas as pd


def build_skill_vocabulary(
    job_df: pd.DataFrame
) -> list[str]:

    vocabulary = set()

    for skills in job_df["extracted_skills"]:

        for skill in skills:
            vocabulary.add(skill)

    return sorted(vocabulary)


def skills_to_vector(
    skills: list[str],
    vocabulary: list[str]
) -> list[int]:

    skill_set = set(skills)

    vector = []

    for skill in vocabulary:

        if skill in skill_set:
            vector.append(1)
        else:
            vector.append(0)

    return vector


def build_job_features(
    job_df: pd.DataFrame
):

    vocabulary = build_skill_vocabulary(
        job_df
    )

    vectors = []

    for skills in job_df["extracted_skills"]:

        vector = skills_to_vector(
            skills,
            vocabulary
        )

        vectors.append(vector)

    feature_matrix = pd.DataFrame(
        vectors,
        columns=vocabulary
    )

    return feature_matrix, vocabulary
def build_student_vector(
    student_skills: list[str],
    vocabulary: list[str]
) -> list[int]:

    student_skill_set = {
        skill.lower().strip()
        for skill in student_skills
    }

    vector = []

    for skill in vocabulary:

        if skill in student_skill_set:
            vector.append(1)
        else:
            vector.append(0)

    return vector