import chromadb
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict
from pypdf import PdfReader
import os
from agno.tools import Toolkit

class VectorStore:
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(name="documents")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def add_documents(self, documents: List[str]):
        embeddings = self.model.encode(documents).tolist()
        ids = [str(i) for i in range(len(documents))]
        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            ids=ids
        )

    def load_pdf(self, pdf_path: str, chunk_size: int = 1000):
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        # Simple chunking
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        self.add_documents(chunks)

    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        query_embedding = self.model.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        return [{'content': doc, 'id': id} for doc, id in zip(results['documents'][0], results['ids'][0])]

class RagTools(Toolkit):
    def __init__(self):
        super().__init__(name="rag_tools")
        self.vs = VectorStore()
        self.register(self.retrieve_documents)

    def retrieve_documents(self, query: str, top_k: int = 5) -> str:
        """
        Retrieve relevant documents from the knowledge base based on the query.

        Args:
            query: The search query
            top_k: Number of top results to return

        Returns:
            str: Concatenated content of retrieved documents
        """
        results = self.vs.search(query, top_k)
        if not results:
            return "No relevant documents found."
        return "\n\n".join([f"Document {r['id']}: {r['content']}" for r in results])

# Example usage
if __name__ == "__main__":
    vs = VectorStore()
    # Add some sample documents
    sample_docs = [
        "Artificial Intelligence in Finance: AI is transforming the financial industry by automating processes and improving decision-making.",
        "Future of AI in Banking: Banks are adopting AI for fraud detection, personalized services, and risk assessment.",
        "Machine Learning Applications: ML algorithms are used for stock prediction, credit scoring, and algorithmic trading."
    ]
    vs.add_documents(sample_docs)
    print("Documents added.")
    results = vs.search("AI in finance")
    print(results)