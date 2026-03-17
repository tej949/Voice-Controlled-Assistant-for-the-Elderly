from langchain.text_splitter import RecursiveCharacterTextSplitter

class Chunker:
    def __init__(self, chunk_size=500, chunk_overlap=50):
        # We use a relatively small chunk size to ensure precision for elderly queries
        # and to keep generation focused.
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ".", " ", ""]
        )

    def split_documents(self, documents):
        """Splits a list of documents into smaller chunks."""
        return self.text_splitter.split_documents(documents)
