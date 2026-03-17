from langchain_huggingface import HuggingFaceEmbeddings

class EmbeddingsManager:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        """
        Initializes the HuggingFace embeddings model.
        all-MiniLM-L6-v2 is fast, runs well on CPU, and is free.
        """
        self.embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )

    def get_embeddings(self):
        return self.embeddings
