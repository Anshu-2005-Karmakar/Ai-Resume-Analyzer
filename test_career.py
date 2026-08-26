from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.ml.career_matcher import (
    analyze_career
)


df = prepare_job_dataset(
    "data/raw/dataset.csv"
)


student_skills = [
    "python",
    "pandas",
    "numpy",
    "sql",
    "scikit-learn"
]


result = analyze_career(
    job_df=df,
    student_skills=student_skills,
    target_career="Machine Learning Engineer",
    internship_completed=True
)


print("\n")
print("=" * 60)

print(
    "TARGET CAREER:",
    result["target_career"]
)

print(
    "CAREER MATCH:",
    result["career_match_score"],
    "%"
)

print(
    "INTERNSHIP BONUS:",
    result["internship_bonus"]
)

print("=" * 60)


print("\nBEST SKILL MATCH")

best = result["best_skill_match"]

print(
    "Job:",
    best["job_title"]
)

print(
    "Company:",
    best["company"]
)

print(
    "Skill Match:",
    best["skill_gap"]
    ["match_percentage"],
    "%"
)


print("\nMATCHED SKILLS")

for skill in best["skill_gap"][
    "matched_skills"
]:

    print("✓", skill)


print("\nMISSING SKILLS")

for skill in best["skill_gap"][
    "missing_skills"
]:

    print("✗", skill)


print("\nSIMILAR JOBS")

for job in result["similar_jobs"]:

    print(
        job["job_title"],
        "|",
        job["similarity_score"],
        "%"
    )