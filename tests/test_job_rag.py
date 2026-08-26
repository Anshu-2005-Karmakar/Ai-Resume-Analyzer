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


def test_job_agent():

    # Load dataset
    df = prepare_job_dataset(
        "data/raw/dataset.csv"
    )

    # Convert jobs to documents
    documents = create_job_documents(
        df
    )

    # Store documents
    store = JobVectorStore(
        collection_name="test_job_agent"
    )

    store.add_documents(
        documents
    )

    # Create agent
    agent = JobAgent()

    # Use the same collection
    agent.retriever.vector_store = store

    result = agent.analyze(
        target_career="Machine Learning Engineer",

        student_skills=[
            "python",
            "pandas",
            "numpy",
            "sql",
            "scikit-learn"
        ]
    )

    assert result is not None