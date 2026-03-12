"""
Search Engine for Yoruba Cultural Platform
Integrates vector search with traditional keyword search for comprehensive results
"""

from typing import List, Dict, Any, Optional
import re
from .vector_store import YorubaVectorStore, ContentIndexer

class YorubaSearchEngine:
    def __init__(self, vector_store: YorubaVectorStore):
        """
        Initialize search engine with vector store
        
        Args:
            vector_store: Initialized vector store for semantic search
        """
        self.vector_store = vector_store
        self.indexer = ContentIndexer(vector_store)
        
    def search(self, 
              query: str, 
              search_type: str = "hybrid",
              content_types: Optional[List[str]] = None,
              top_k: int = 10,
              semantic_threshold: float = 0.6) -> List[Dict[str, Any]]:
        """
        Comprehensive search across Yoruba cultural content
        
        Args:
            query: Search query (can be Yoruba or English)
            search_type: "semantic", "keyword", or "hybrid"
            content_types: Filter by content type ["odu_verse", "proverb", "orisa"]
            top_k: Number of results to return
            semantic_threshold: Minimum similarity score for semantic search
            
        Returns:
            List of search results with relevance scores
        """
        if search_type == "semantic":
            return self._semantic_search(query, content_types, top_k, semantic_threshold)
        elif search_type == "keyword":
            return self._keyword_search(query, content_types, top_k)
        else:  # hybrid
            return self._hybrid_search(query, content_types, top_k, semantic_threshold)
    
    def _semantic_search(self, query: str, content_types: Optional[List[str]], top_k: int, threshold: float) -> List[Dict[str, Any]]:
        """Pure semantic search using vector embeddings"""
        results = self.vector_store.search(query, top_k * 2, threshold)
        
        # Filter by content type if specified
        if content_types:
            results = [r for r in results if r['metadata']['type'] in content_types]
        
        return results[:top_k]
    
    def _keyword_search(self, query: str, content_types: Optional[List[str]], top_k: int) -> List[Dict[str, Any]]:
        """Traditional keyword search with Yoruba character normalization"""
        # Normalize Yoruba characters for better matching
        normalized_query = self._normalize_yoruba(query)
        
        results = []
        for i, (doc, meta) in enumerate(zip(self.vector_store.documents, self.vector_store.metadata)):
            if content_types and meta['type'] not in content_types:
                continue
                
            normalized_doc = self._normalize_yoruba(doc)
            
            # Calculate keyword match score
            score = self._calculate_keyword_score(normalized_query, normalized_doc)
            
            if score > 0:
                results.append({
                    'text': doc,
                    'metadata': meta,
                    'score': score,
                    'match_type': 'keyword'
                })
        
        # Sort by score and return top_k
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:top_k]
    
    def _hybrid_search(self, query: str, content_types: Optional[List[str]], top_k: int, threshold: float) -> List[Dict[str, Any]]:
        """Combine semantic and keyword search for best results"""
        # Get semantic results
        semantic_results = self._semantic_search(query, content_types, top_k, threshold)
        semantic_ids = {id(r['metadata']) for r in semantic_results}
        
        # Get keyword results
        keyword_results = self._keyword_search(query, content_types, top_k)
        
        # Remove duplicates from keyword results
        keyword_results = [r for r in keyword_results if id(r['metadata']) not in semantic_ids]
        
        # Combine and re-rank
        combined_results = semantic_results + keyword_results
        
        # Re-rank based on query terms and semantic similarity
        for result in combined_results:
            if result.get('match_type') != 'keyword':
                # Add keyword relevance to semantic results
                keyword_boost = self._calculate_keyword_score(query.lower(), result['text'].lower()) * 0.3
                result['score'] = result['score'] + keyword_boost
                result['match_type'] = 'hybrid'
        
        # Sort by final score and return top_k
        combined_results.sort(key=lambda x: x['score'], reverse=True)
        return combined_results[:top_k]
    
    def _normalize_yoruba(self, text: str) -> str:
        """Normalize Yoruba text for consistent search"""
        # Common Yoruba character normalizations
        replacements = {
            'à': 'a', 'á': 'a', 'ā': 'a',
            'è': 'e', 'é': 'e', 'ē': 'e',
            'ẹ': 'e', 'ẹ̀': 'e', 'ẹ́': 'e', 'ẹ̄': 'e',
            'ì': 'i', 'í': 'i', 'ī': 'i',
            'ò': 'o', 'ó': 'o', 'ō': 'o',
            'ọ': 'o', 'ọ̀': 'o', 'ọ́': 'o', 'ọ̄': 'o',
            'ù': 'u', 'ú': 'u', 'ū': 'u',
            'ṣ': 's', 'gb': 'gb', 'ṣ': 's'
        }
        
        normalized = text.lower()
        for old, new in replacements.items():
            normalized = normalized.replace(old, new)
        
        return normalized
    
    def _calculate_keyword_score(self, query: str, document: str) -> float:
        """Calculate keyword match score"""
        query_words = query.split()
        doc_words = document.split()
        
        if not query_words:
            return 0.0
        
        # Count exact matches
        exact_matches = sum(1 for q in query_words if q in doc_words)
        
        # Count partial matches
        partial_matches = 0
        for q in query_words:
            for d in doc_words:
                if q in d or d in q:
                    partial_matches += 0.5
                    break
        
        # Calculate score
        total_possible = len(query_words)
        score = (exact_matches + partial_matches) / total_possible
        
        return min(score, 1.0)
    
    def suggest_corrections(self, query: str, max_suggestions: int = 3) -> List[str]:
        """Suggest spelling corrections for Yoruba queries"""
        # Simple edit distance based suggestions
        suggestions = []
        
        # Common Yoruba words for suggestions
        common_words = [
            'ifa', 'odu', 'orisa', 'proverb', 'yoruba',
            'ogbe', 'oyeku', 'iwori', 'irosun',
            'owonrin', 'oshe', 'ofun', 'bara',
            'iwapele', 'ase', 'ori', 'egungun'
        ]
        
        for word in common_words:
            distance = self._edit_distance(query.lower(), word)
            if distance <= 2 and distance > 0:  # Close but not exact
                suggestions.append((word, distance))
        
        # Sort by edit distance and return top suggestions
        suggestions.sort(key=lambda x: x[1])
        return [word for word, _ in suggestions[:max_suggestions]]
    
    def _edit_distance(self, s1: str, s2: str) -> int:
        """Calculate Levenshtein distance between two strings"""
        if len(s1) < len(s2):
            return self._edit_distance(s2, s1)
        
        if len(s2) == 0:
            return len(s1)
        
        previous_row = list(range(len(s2) + 1))
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        
        return previous_row[-1]


class SearchFilters:
    """Utility class for search filtering and faceting"""
    
    @staticmethod
    def filter_by_content_type(results: List[Dict[str, Any]], content_types: List[str]) -> List[Dict[str, Any]]:
        """Filter results by content type"""
        return [r for r in results if r['metadata']['type'] in content_types]
    
    @staticmethod
    def filter_by_category(results: List[Dict[str, Any]], categories: List[str]) -> List[Dict[str, Any]]:
        """Filter results by category (for proverbs)"""
        return [r for r in results 
                if r['metadata'].get('category') in categories]
    
    @staticmethod
    def get_facets(results: List[Dict[str, Any]]) -> Dict[str, List[str]]:
        """Extract search facets from results"""
        facets = {
            'content_types': [],
            'categories': [],
            'odu_names': []
        }
        
        for result in results:
            meta = result['metadata']
            content_type = meta.get('type')
            if content_type and content_type not in facets['content_types']:
                facets['content_types'].append(content_type)
            
            category = meta.get('category')
            if category and category not in facets['categories']:
                facets['categories'].append(category)
            
            odu_name = meta.get('odu_name')
            if odu_name and odu_name not in facets['odu_names']:
                facets['odu_names'].append(odu_name)
        
        return facets
