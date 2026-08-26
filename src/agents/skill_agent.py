from collections import Counter

from src.ml.skill_gap import (
    calculate_skill_gap
)


class SkillAgent:

    def analyze(
        self,
        student_skills: list[str],
        job_results: dict | list
    ) -> dict:
        """
        Analyze student skills against
        retrieved market requirements.
        """

        if not job_results:

            return {
                "status": "No job information available",
                "matched_skills": [],
                "missing_skills": [],
                "skill_frequency": {}
            }

        # --------------------------------
        # Extract retrieved job metadata
        # --------------------------------

        documents = job_results.get(
            "documents",
            [[]]
        )

        metadatas = job_results.get(
            "metadatas",
            [[]]
        )

        documents = (
            documents[0]
            if documents
            else []
        )

        metadatas = (
            metadatas[0]
            if metadatas
            else []
        )

        # --------------------------------
        # Collect skills
        # --------------------------------

        skill_counter = Counter()

        for metadata in metadatas:

            required_skills = metadata.get(
                "required_skills",
                ""
            )

            if not required_skills:
                continue

            skills = [
                skill.strip().lower()
                for skill
                in required_skills.split(",")
                if skill.strip()
            ]

            for skill in skills:
                skill_counter[skill] += 1

        market_skills = [
            skill
            for skill, count
            in skill_counter.most_common()
        ]

        # --------------------------------
        # Calculate skill gap
        # --------------------------------

        gap = calculate_skill_gap(
            student_skills=student_skills,
            required_skills=market_skills
        )

        return {

            "status":
                "Skill analysis completed",

            "student_skills":
                sorted(
                    set(
                        skill.lower().strip()
                        for skill
                        in student_skills
                    )
                ),

            "market_skills":
                market_skills,

            "matched_skills":
                gap[
                    "matched_skills"
                ],

            "missing_skills":
                gap[
                    "missing_skills"
                ],

            "skill_frequency":
                dict(skill_counter),

            "market_skill_count":
                len(market_skills),

            "retrieved_job_count":
                len(documents)
        }