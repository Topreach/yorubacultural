"""
Text Embedding Module for Yoruba Cultural Platform
Handles multilingual embeddings for Yoruba and English content
"""

from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict, Any

class YorubaEmbedder:
    def __init__(self):
        # Initialize with multilingual model
        self.model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
        
    def embed_text(self, text: str, language: str = "auto") -> np.ndarray:
        """
        Generate embeddings for text with language awareness
        
        Args:
            text: Input text to embed
            language: Language code ("en", "yo", or "auto")
            
        Returns:
            numpy array of embeddings
        """
        # Preprocess Yoruba text with tone marks
        if language == "yo" or (language == "auto" and self._detect_yoruba(text)):
            text = self._preprocess_yoruba(text)
            
        return self.model.encode(text)
    
    def embed_batch(self, texts: List[str], language: str = "auto") -> np.ndarray:
        """Generate embeddings for multiple texts"""
        if language == "yo" or (language == "auto" and any(self._detect_yoruba(t) for t in texts)):
            texts = [self._preprocess_yoruba(t) for t in texts]
            
        return self.model.encode(texts)
    
    def _detect_yoruba(self, text: str) -> bool:
        """Simple Yoruba language detection based on diacritics"""
        yoruba_chars = set('àáèéìíòóùúẁỳẃýÀÁÈÉÌÍÒÓÙÚẀỲẴÝ')
        return any(char in yoruba_chars for char in text)
    
    def _preprocess_yoruba(self, text: str) -> str:
        """Preprocess Yoruba text for better embedding quality"""
        # Normalize tone marks
        replacements = {
            'à': 'a', 'á': 'a', 'è': 'e', 'é': 'e',
            'ì': 'i', 'í': 'i', 'ò': 'o', 'ó': 'o',
            'ù': 'u', 'ú': 'u', 'ẹ': 'e', 'ọ': 'o',
            'ṣ': 's', 'ṣ': 's'
        }
        
        for old, new in replacements.items():
            text = text.replace(old, new)
            
        return text
    
    def compute_similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """Compute cosine similarity between two embeddings"""
        return np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))
    
    def search_similar(self, query_embedding: np.ndarray, corpus_embeddings: np.ndarray, 
                      threshold: float = 0.7) -> List[Dict[str, Any]]:
        """Find similar embeddings in corpus"""
        similarities = np.dot(corpus_embeddings, query_embedding) / (
            np.linalg.norm(corpus_embeddings, axis=1) * np.linalg.norm(query_embedding)
        )
        
        results = []
        for i, similarity in enumerate(similarities):
            if similarity >= threshold:
                results.append({
                    'index': i,
                    'similarity': float(similarity)
                })
        
        return sorted(results, key=lambda x: x['similarity'], reverse=True)
