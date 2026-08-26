import chromadb

from sentence_transformers import SentenceTransformer


class JobVectorStore:

    def __init__(
        self,
        collection_name="job_market"
    ):

        self.client = chromadb.PersistentClient(
            path="data/knowledge_base/chroma"
        )

        self.collection = (
            self.client.get_or_create_collection(
                name=collection_name
            )
        )

        self.embedding_model = (
            SentenceTransformer(
                "all-MiniLM-L6-v2"
            )
        )

    def add_documents(
        self,
        documents: list[dict]
    ):

        if not documents:
            return

        ids = [
            document["id"]
            for document in documents
        ]

        texts = [
            document["text"]
            for document in documents
        ]

        metadatas = [
            document["metadata"]
            for document in documents
        ]

        embeddings = (
            self.embedding_model
            .encode(texts)
            .tolist()
        )

        self.collection.upsert(
            ids=ids,
            documents=texts,
            metadatas=metadatas,
            embeddings=embeddings
        )

    def search(
        self,
        query: str,
        top_k: int = 5
    ):

        query_embedding = (
            self.embedding_model
            .encode([query])
            .tolist()
        )

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )

        return results