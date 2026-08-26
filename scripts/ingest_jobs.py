from src.preprocessing.job_pipeline import (
    prepare_job_dataset
)

from src.rag.ingestion import (
    create_job_documents
)

from src.rag.vector_store import (
    JobVectorStore
)


DATASET_PATH = (
    "data/raw/dataset.csv"
)


def main():

    print(
        "Loading job dataset..."
    )

    df = prepare_job_dataset(
        DATASET_PATH
    )

    print(
        f"Loaded {len(df)} jobs."
    )

    print(
        "Creating RAG documents..."
    )

    documents = create_job_documents(
        df
    )

    print(
        f"Created {len(documents)} documents."
    )

    print(
        "Creating vector store..."
    )

    store = JobVectorStore(
        collection_name="job_market"
    )

    store.add_documents(
        documents
    )

    print(
        "Job documents successfully "
        "added to ChromaDB."
    )


if __name__ == "__main__":
    main()