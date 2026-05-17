from documents import documents

from model_loader import ModelLoader

from vector_store import VectorStore

from config import TOP_K_RESULTS

class SemanticSearchEngine:

    def __init__(self):

        self.model_loader = ModelLoader()

        print("Loading AI model...")

        self.document_embeddings = (
            self.model_loader.encode(documents)
        )

        print("Generating embeddings completed.")

        self.vector_store = VectorStore(
            self.document_embeddings
        )

        print("FAISS index initialized.")

    def search(self, query):

        query_embedding = (
            self.model_loader.encode([query])
        )

        distances, indices = (
            self.vector_store.search(
                query_embedding,
                TOP_K_RESULTS
            )
        )

        results = []

        for index in indices[0]:

            results.append(documents[index])

        return results