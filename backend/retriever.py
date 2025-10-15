"""
MODULE 2: Retriever for Qdrant Vector Database
Retrieve relevant context for quiz questions
"""

import os
import logging
from typing import List, Dict
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Qdrant
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class GradeRetriever:
    """Retrieve relevant context from Grade 3 Science PDFs"""
    
    def __init__(
        self,
        collection_name: str = None,
        qdrant_url: str = None,
        top_k: int = 4
    ):
        self.collection_name = collection_name or os.getenv("QDRANT_COLLECTION_NAME", "grade3_science")
        self.qdrant_url = qdrant_url or os.getenv("QDRANT_URL", "http://localhost:6333")
        self.top_k = top_k
        
        self.client = QdrantClient(url=self.qdrant_url)
        self.embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        self.vectorstore = Qdrant(
            client=self.client,
            collection_name=self.collection_name,
            embeddings=self.embeddings
        )
        
    def retrieve(self, query: str, k: int = None) -> List[Dict]:
        """
        Retrieve relevant documents for a query
        
        Args:
            query: Search query
            k: Number of documents to retrieve
            
        Returns:
            List of documents with content and metadata
        """
        k = k or self.top_k
        
        logger.info(f"Retrieving top {k} documents for query: {query[:50]}...")
        
        results = self.vectorstore.similarity_search_with_score(query, k=k)
        
        documents = []
        for doc, score in results:
            documents.append({
                "content": doc.page_content,
                "metadata": doc.metadata,
                "score": score
            })
            logger.debug(f"Retrieved doc with score {score:.4f}: {doc.metadata}")
        
        return documents
    
    def retrieve_context_string(self, query: str, k: int = None) -> str:
        """
        Retrieve and format context as a single string
        
        Args:
            query: Search query
            k: Number of documents to retrieve
            
        Returns:
            Formatted context string
        """
        documents = self.retrieve(query, k=k)
        
        context_parts = []
        for i, doc in enumerate(documents, 1):
            booklet = doc["metadata"].get("booklet", "Unknown")
            page = doc["metadata"].get("page", "?")
            content = doc["content"]
            
            context_parts.append(
                f"[Source {i}: {booklet}, Page {page}]\n{content}\n"
            )
        
        return "\n---\n".join(context_parts)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    retriever = GradeRetriever()
    
    test_queries = [
        "What is photosynthesis?",
        "How do forces work?",
        "What causes soil erosion?"
    ]
    
    for query in test_queries:
        print(f"\n🔍 Query: {query}")
        docs = retriever.retrieve(query, k=2)
        print(f"Found {len(docs)} documents")
        for i, doc in enumerate(docs, 1):
            print(f"  {i}. Score: {doc['score']:.4f} | {doc['metadata']['booklet']}")
