import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

class DocumentLoader:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir

    def load_documents(self):
        """Loads all .txt and .pdf files from the data directory."""
        documents = []
        if not os.path.exists(self.data_dir):
            print(f"Directory {self.data_dir} does not exist.")
            return documents

        for filename in os.listdir(self.data_dir):
            file_path = os.path.join(self.data_dir, filename)
            
            try:
                if filename.endswith(".txt"):
                    loader = TextLoader(file_path, encoding='utf-8')
                    documents.extend(loader.load())
                elif filename.endswith(".pdf"):
                    loader = PyPDFLoader(file_path)
                    documents.extend(loader.load())
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
                
        return documents
