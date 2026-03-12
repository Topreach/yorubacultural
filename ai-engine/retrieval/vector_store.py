"""
Vector Store Implementation for Yoruba Cultural Platform
Handles storage and retrieval of text embeddings for semantic search
"""

import numpy as np
import json
from typing import List, Dict, Any, Optional
from sentence_transformers import SentenceTransformer
import faiss
import pickle
import os

class YorubaVectorStore:
    def __init__(self, dimension: int = 384):
        """
        Initialize vector store for multilingual Yoruba content
        
        Args:
            dimension: Embedding dimension (384 for MiniLM model)
        """
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
        self.documents = []
        self.metadata = []
        self.embedder = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
        
    def add_documents(self, texts: List[str], metadata: List[Dict[str, Any]]) -> None:
        """
        Add documents to the vector store
        
        Args:
            texts: List of document texts
            metadata: List of metadata dictionaries for each document
        """
        if len(texts) != len(metadata):
            raise ValueError("Texts and metadata must have same length")
        
        # Generate embeddings
        embeddings = self.embedder.encode(texts, convert_to_numpy=True)
        
        # Normalize embeddings for cosine similarity
        embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
        
        # Add to FAISS index
        self.index.add(embeddings)
        
        # Store documents and metadata
        self.documents.extend(texts)
        self.metadata.extend(metadata)
    
    def search(self, query: str, top_k: int = 10, threshold: float = 0.7) -> List[Dict[str, Any]]:
        """
        Search for similar documents
        
        Args:
            query: Search query text
            top_k: Number of results to return
            threshold: Similarity threshold
            
        Returns:
            List of search results with scores and metadata
        """
        # Generate query embedding
        query_embedding = self.embedder.encode([query], convert_to_numpy=True)
        query_embedding = query_embedding / np.linalg.norm(query_embedding, axis=1, keepdims=True)
        
        # Search in FAISS index
        scores, indices = self.index.search(query_embedding, min(top_k, len(self.documents)))
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if score >= threshold and idx != -1:  # FAISS returns -1 for invalid indices
                results.append({
                    'text': self.documents[idx],
                    'metadata': self.metadata[idx],
                    'score': float(score)
                })
        
        return results
    
    def save(self, file_path: str) -> None:
        """Save the vector store to disk"""
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        # Save FAISS index
        faiss.write_index(self.index, f"{file_path}.faiss")
        
        # Save documents and metadata
        store_data = {
            'documents': self.documents,
            'metadata': self.metadata
        }
        with open(f"{file_path}.pkl", 'wb') as f:
            pickle.dump(store_data, f)
    
    def load(self, file_path: str) -> None:
        """Load the vector store from disk"""
        # Load FAISS index
        self.index = faiss.read_index(f"{file_path}.faiss")
        
        # Load documents and metadata
        with open(f"{file_path}.pkl", 'rb') as f:
            store_data = pickle.load(f)
        
        self.documents = store_data['documents']
        self.metadata = store_data['metadata']
    
    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about the vector store"""
        return {
            'total_documents': len(self.documents),
            'dimension': self.dimension,
            'index_type': 'FAISS IndexFlatIP',
            'embedding_model': 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
        }


class ContentIndexer:
    """Utility class for indexing different types of content"""
    
    def __init__(self, vector_store: YorubaVectorStore):
        self.vector_store = vector_store
    
    def index_odu_verses(self, odu_data: List[Dict[str, Any]]) -> None:
        """Index Odù verses for search"""
        texts = []
        metadata = []
        
        for odu in odu_data:
            for verse in odu.get('verses', []):
                # Combine Yoruba and English for better search
                combined_text = f"{verse.get('text_yoruba', '')} {verse.get('text_english', '')}"
                texts.append(combined_text)
                
                metadata.append({
                    'type': 'odu_verse',
                    'odu_id': odu.get('id'),
                    'odu_name': odu.get('name_yoruba'),
                    'verse_number': verse.get('verse_number'),
                    'yoruba': verse.get('text_yoruba'),
                    'english': verse.get('text_english'),
                    'interpretation': verse.get('interpretation')
                })
        
        self.vector_store.add_documents(texts, metadata)
    
    def index_proverbs(self, proverbs_data: List[Dict[str, Any]]) -> None:
        """Index proverbs for search"""
        texts = []
        metadata = []
        
        for proverb in proverbs_data:
            # Combine proverb text and meaning
            combined_text = f"{proverb.get('yoruba', '')} {proverb.get('english', '')} {proverb.get('meaning', '')}"
            texts.append(combined_text)
            
            metadata.append({
                'type': 'proverb',
                'id': proverb.get('id'),
                'yoruba': proverb.get('yoruba'),
                'english': proverb.get('english'),
                'meaning': proverb.get('meaning'),
                'category': proverb.get('category'),
                'pronunciation': proverb.get('pronunciation_guide')
            })
        
        self.vector_store.add_documents(texts, metadata)
    
    def index_orisa(self, orisa_data: List[Dict[str, Any]]) -> None:
        """Index Orisa information for search"""
        texts = []
        metadata = []
        
        for orisa in orisa_data:
            # Combine name, description, and attributes
            combined_text = f"{orisa.get('name_yoruba', '')} {orisa.get('name_english', '')} {orisa.get('description', '')} {' '.join(orisa.get('attributes', []))}"
            texts.append(combined_text)
            
            metadata.append({
                'type': 'orisa',
                'id': orisa.get('id'),
                'name_yoruba': orisa.get('name_yoruba'),
                'name_english': orisa.get('name_english'),
                'domain': orisa.get('domain'),
                'attributes': orisa.get('attributes'),
                'symbols': orisa.get('symbols')
            })
        
        self.vector_store.add_documents(texts, metadata)
