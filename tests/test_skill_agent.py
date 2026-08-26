from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.rag.ingestion import (
    create_job_documents
)

from src.rag.vector_store import (
    JobVectorStore
)

from src.agents.job_agent import (
    JobAgent
)

from src.agents.skill_agent import (
    SkillAgent
)


def test_skill_agent():

    # =================================
    # 1. Load jobs
    # =================================

    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    # =================================
    # 2. Create RAG documents
    # =================================

    documents = create_job_documents(
        df
    )

    # =================================
    # 3. Create vector store
    # =================================

    store = JobVectorStore(
        collection_name="test_skill_agent_v3"
    )

    store.add_documents(
        documents
    )

    # =================================
    # 4. Job Agent
    # =================================

    job_agent = JobAgent()

    # Use our test vector store
    job_agent.retriever.vector_store = store

    job_results = job_agent.analyze(
        target_career=(
            "Machine Learning Engineer"
        ),

        student_skills=[
            "python",
            "pandas",
            "numpy",
            "sql",
            "scikit-learn"
        ]
    )

    # =================================
    # 5. Skill Agent
    # =================================

    skill_agent = SkillAgent()

    result = skill_agent.analyze(
        student_skills=[
            "python",
            "pandas",
            "numpy",
            "sql",
            "scikit-learn"
        ],

        job_results=job_results
    )

    # =================================
    # 6. Assertions
    # =================================

    assert result[
        "status"
    ] == "Skill analysis completed"

    assert "matched_skills" in result

    assert "missing_skills" in result

    assert "market_skills" in result

    assert "skill_frequency" in result