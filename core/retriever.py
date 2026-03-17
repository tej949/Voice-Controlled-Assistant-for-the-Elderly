from langchain.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

class HybridRetrieverManager:
    def __init__(self, vector_store, documents, k_semantic=5, k_keyword=5):
        """
        Initializes a Hybrid Retriever using EnsembleRetriever for Reciprocal Rank Fusion (RRF).
        We give slightly more weight to semantic search (0.6) compared to sparse BM25 (0.4).
        """
        # Semantic Retriever from ChromaDB
        self.vector_retriever = vector_store.as_retriever(search_kwargs={"k": k_semantic})
        
        # Sparse BM25 Retriever for exact keyword matching (especially acronyms)
        self.bm25_retriever = BM25Retriever.from_documents(documents)
        self.bm25_retriever.k = k_keyword
        
        # Combine them using an EnsembleRetriever (implements Reciprocal Rank Fusion)
        self.ensemble_retriever = EnsembleRetriever(
            retrievers=[self.vector_retriever, self.bm25_retriever],
            weights=[0.6, 0.4]
        )

    def get_retriever(self):
        return self.ensemble_retriever

    def retrieve(self, query):
        """Retrieve relevant context documents for a query."""
        return self.ensemble_retriever.invoke(query)
