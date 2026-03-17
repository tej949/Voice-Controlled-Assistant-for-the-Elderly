import os
from langchain_chroma import Chroma
from core.embeddings import EmbeddingsManager

class VectorStoreManager:
    def __init__(self, persist_directory="./chroma_db"):
        self.persist_directory = persist_directory
        self.embeddings = EmbeddingsManager().get_embeddings()
        self.vector_store = None

    def initialize_db(self, chunks):
        """Initializes a new ChromaDB instance with the provided document chunks."""
        print(f"Initializing ChromaDB with {len(chunks)} chunks...")
        self.vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        print("ChromaDB initialized and persisted.")
        return self.vector_store

    def get_vector_store(self):
        """Returns the vector store if it already exists."""
        if os.path.exists(self.persist_directory):
            self.vector_store = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
            return self.vector_store
        else:
            print("Vector store does not exist. Please initialize it first.")
            return None
