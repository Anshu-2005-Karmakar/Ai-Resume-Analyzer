from src.agents.job_agent import (
    JobAgent
)

from src.agents.skill_agent import (
    SkillAgent
)

from src.agents.roadmap_agent import (
    RoadmapAgent
)


class CareerOrchestrator:

    def __init__(self):

        self.job_agent = JobAgent()

        self.skill_agent = (
            SkillAgent()
        )

        self.roadmap_agent = (
            RoadmapAgent()
        )

    def analyze_student(
        self,
        target_career: str,
        student_skills: list[str],
        internship_completed: bool,
        ml_analysis: dict
    ) -> dict:

        # =================================
        # Agent 1: Job Agent
        # =================================

        job_results = (
            self.job_agent.analyze(
                target_career=
                    target_career,

                student_skills=
                    student_skills
            )
        )

        # =================================
        # Agent 2: Skill Agent
        # =================================

        skill_results = (
            self.skill_agent.analyze(
                student_skills=
                    student_skills,

                job_results=
                    job_results
            )
        )

        # =================================
        # Retrieve job context
        # =================================

        documents = job_results.get(
            "documents",
            [[]]
        )

        documents = (
            documents[0]
            if documents
            else []
        )

        job_market_context = (
            "\n\n".join(
                documents[:5]
            )
        )

        # =================================
        # Agent 3: Roadmap Agent
        # =================================

        roadmap = (
            self.roadmap_agent
            .create_roadmap(

                target_career=
                    target_career,

                student_skills=
                    student_skills,

                missing_skills=
                    skill_results[
                        "missing_skills"
                    ],

                internship_completed=
                    internship_completed,

                job_market_context=
                    job_market_context
            )
        )

        # =================================
        # Final Result
        # =================================

        return {

            "target_career":
                target_career,

            "student_skills":
                student_skills,

            "internship_completed":
                internship_completed,

            "ml_analysis":
                ml_analysis,

            "job_market":
                job_results,

            "skill_analysis":
                skill_results,

            "learning_roadmap":
                roadmap
        }