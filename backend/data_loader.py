"""
MODULE 2: PDF Loader & Qdrant Embedding
Load Grade 3 Science PDFs into Qdrant vector database
"""

import os
from pathlib import Path
from typing import List, Dict
import logging
from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class PDFLoader:
    """Load and process Grade 3 Science PDFs"""
    
    def __init__(
        self,
        data_dir: str = "../data",
        chunk_size: int = 600,
        chunk_overlap: int = 100
    ):
        self.data_dir = Path(data_dir)
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        
    def load_pdf(self, pdf_path: Path) -> List[Dict[str, str]]:
        """Load a single PDF and extract text with metadata"""
        logger.info(f"Loading PDF: {pdf_path.name}")
        
        reader = PdfReader(str(pdf_path))
        documents = []
        
        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text()
            if text.strip():
                documents.append({
                    "text": text,
                    "metadata": {
                        "source": pdf_path.name,
                        "page": page_num,
                        "booklet": pdf_path.stem.replace("Easy_", "").replace("_Grade3_Sep_2025", "")
                    }
                })
        
        logger.info(f"Extracted {len(documents)} pages from {pdf_path.name}")
        return documents
    
    def load_all_pdfs(self) -> List[Dict[str, str]]:
        """Load all PDFs from data directory"""
        all_documents = []
        pdf_files = list(self.data_dir.glob("*.pdf"))
        
        if not pdf_files:
            logger.warning(f"No PDF files found in {self.data_dir}")
            return all_documents
        
        logger.info(f"Found {len(pdf_files)} PDF files")
        
        for pdf_path in pdf_files:
            documents = self.load_pdf(pdf_path)
            all_documents.extend(documents)
        
        logger.info(f"Total documents loaded: {len(all_documents)}")
        return all_documents
    
    def chunk_documents(self, documents: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """Split documents into chunks"""
        chunked_docs = []
        
        for doc in documents:
            chunks = self.text_splitter.split_text(doc["text"])
            
            for chunk_id, chunk in enumerate(chunks):
                chunked_docs.append({
                    "text": chunk,
                    "metadata": {
                        **doc["metadata"],
                        "chunk_id": chunk_id
                    }
                })
        
        logger.info(f"Created {len(chunked_docs)} chunks from {len(documents)} documents")
        return chunked_docs


def load_pdf_to_qdrant(
    collection_name: str = None,
    data_dir: str = "../data",
    qdrant_url: str = None,
    force_reload: bool = False
) -> QdrantClient:
    """
    MODULE 2 EXIT CRITERIA: Load PDFs into Qdrant
    
    Returns:
        QdrantClient instance
    """
    collection_name = collection_name or os.getenv("QDRANT_COLLECTION_NAME", "grade3_science")
    qdrant_url = qdrant_url or os.getenv("QDRANT_URL", "http://localhost:6333")
    openai_api_key = os.getenv("OPENAI_API_KEY")
    
    logger.info(f"Connecting to Qdrant at {qdrant_url}")
    logger.info(f"Collection: {collection_name}")
    
    client = QdrantClient(url=qdrant_url)
    
    openai_client = OpenAI(api_key=openai_api_key)
    
    collections = client.get_collections().collections
    collection_exists = any(col.name == collection_name for col in collections)
    
    if collection_exists and not force_reload:
        logger.info(f"Collection '{collection_name}' already exists. Skipping load...")
        return client
    
    if collection_exists and force_reload:
        logger.info(f"Deleting existing collection '{collection_name}'...")
        client.delete_collection(collection_name)
    
    loader = PDFLoader(data_dir=data_dir)
    documents = loader.load_all_pdfs()
    
    if not documents:
        raise ValueError(f"No documents loaded from {data_dir}")
    
    chunked_docs = loader.chunk_documents(documents)
    
    texts = [doc["text"] for doc in chunked_docs]
    metadatas = [doc["metadata"] for doc in chunked_docs]
    
    logger.info(f"Embedding {len(texts)} text chunks...")
    
    response = openai_client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    
    embeddings = [item.embedding for item in response.data]
    vector_dim = len(embeddings[0])
    
    logger.info(f"Generated {len(embeddings)} embeddings of dimension {vector_dim}")
    
    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=vector_dim, distance=Distance.COSINE)
    )
    
    points = [
        PointStruct(
            id=idx,
            vector=embedding,
            payload={"text": text, **metadata}
        )
        for idx, (embedding, text, metadata) in enumerate(zip(embeddings, texts, metadatas))
    ]
    
    logger.info(f"Uploading {len(points)} points to Qdrant...")
    client.upsert(collection_name=collection_name, points=points)
    
    logger.info(f"Successfully loaded {len(points)} chunks into Qdrant collection '{collection_name}'")
    
    return client


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    client = load_pdf_to_qdrant(force_reload=True)
    print("✅ PDF loading complete!")
