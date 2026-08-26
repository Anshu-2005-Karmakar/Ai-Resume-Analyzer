from src.rag.vector_store import (
    JobVectorStore
)


class JobRetriever:

    def __init__(self):

        self.vector_store = JobVectorStore()

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ):

        return self.vector_store.search(
            query=query,
            top_k=top_k
        )