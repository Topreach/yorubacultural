"""
Yoruba Tone Analyzer for AI Engine
Analyzes and processes Yoruba text with tone marks for pronunciation and meaning
"""

import re
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass

@dataclass
class ToneMark:
    """Represents a tone mark in Yoruba"""
    character: str
    tone: str  # high, mid, low
    diacritic: str
    base_char: str

class YorubaToneAnalyzer:
    """Analyzer for Yoruba tone patterns and pronunciation"""
    
    def __init__(self):
        # Define tone marks and their properties
        self.tone_marks = {
            # High tone (acute accent)
            'á': ToneMark('á', 'high', '´', 'a'),
            'é': ToneMark('é', 'high', '´', 'e'),
            'ẹ́': ToneMark('ẹ́', 'high', '´', 'ẹ'),
            'í': ToneMark('í', 'high', '´', 'i'),
            'ó': ToneMark('ó', 'high', '´', 'o'),
            'ọ́': ToneMark('ọ́', 'high', '´', 'ọ'),
            'ú': ToneMark('ú', 'high', '´', 'u'),
            'Á': ToneMark('Á', 'high', '´', 'A'),
            'É': ToneMark('É', 'high', '´', 'E'),
            'Ẹ́': ToneMark('Ẹ́', 'high', '´', 'Ẹ'),
            'Í': ToneMark('Í', 'high', '´', 'I'),
            'Ó': ToneMark('Ó', 'high', '´', 'O'),
            'Ọ́': ToneMark('Ọ́', 'high', '´', 'Ọ'),
            'Ú': ToneMark('Ú', 'high', '´', 'U'),
            
            # Low tone (grave accent)
            'à': ToneMark('à', 'low', '`', 'a'),
            'è': ToneMark('è', 'low', '`', 'e'),
            'ẹ̀': ToneMark('ẹ̀', 'low', '`', 'ẹ'),
            'ì': ToneMark('ì', 'low', '`', 'i'),
            'ò': ToneMark('ò', 'low', '`', 'o'),
            'ọ̀': ToneMark('ọ̀', 'low', '`', 'ọ'),
            'ù': ToneMark('ù', 'low', '`', 'u'),
            'À': ToneMark('À', 'low', '`', 'A'),
            'È': ToneMark('È', 'low', '`', 'E'),
            'Ẹ̀': ToneMark('Ẹ̀', 'low', '`', 'Ẹ'),
            'Ì': ToneMark('Ì', 'low', '`', 'I'),
            'Ò': ToneMark('Ò', 'low', '`', 'O'),
            'Ọ̀': ToneMark('Ọ̀', 'low', '`', 'Ọ'),
            'Ù': ToneMark('Ù', 'low', '`', 'U'),
            
            # Mid tone (macron)
            'ā': ToneMark('ā', 'mid', '¯', 'a'),
            'ē': ToneMark('ē', 'mid', '¯', 'e'),
            'ẹ̄': ToneMark('ẹ̄', 'mid', '¯', 'ẹ'),
            'ī': ToneMark('ī', 'mid', '¯', 'i'),
            'ō': ToneMark('ō', 'mid', '¯', 'o'),
            'ọ̄': ToneMark('ọ̄', 'mid', '¯', 'ọ'),
            'ū': ToneMark('ū', 'mid', '¯', 'u'),
            'Ā': ToneMark('Ā', 'mid', '¯', 'A'),
            'Ē': ToneMark('Ē', 'mid', '¯', 'E'),
            'Ẹ̄': ToneMark('Ẹ̄', 'mid', '¯', 'Ẹ'),
            'Ī': ToneMark('Ī', 'mid', '¯', 'I'),
            'Ō': ToneMark('Ō', 'mid', '¯', 'O'),
            'Ọ̄': ToneMark('Ọ̄', 'mid', '¯', 'Ọ'),
            'Ū': ToneMark('Ū', 'mid', '¯', 'U')
        }
        
        # Special characters
        self.special_chars = {
            'ṣ': {'base': 's', 'type': 's_dot'},
            'Ṣ': {'base': 'S', 'type': 's_dot'},
            'gb': {'base': 'gb', 'type': 'digraph'},
            'Gb': {'base': 'Gb', 'type': 'digraph'}
        }
    
    def analyze_text(self, text: str) -> Dict[str, any]:
        """
        Analyze Yoruba text for tone patterns
        
        Args:
            text: Yoruba text to analyze
            
        Returns:
            Dictionary with tone analysis results
        """
        result = {
            'original_text': text,
            'tone_pattern': [],
            'syllables': [],
            'tone_statistics': {'high': 0, 'mid': 0, 'low': 0},
            'special_chars': [],
            'normalized_text': self.normalize_text(text)
        }
        
        # Analyze each character
        for char in text:
            if char in self.tone_marks:
                tone_info = self.tone_marks[char]
                result['tone_pattern'].append({
                    'character': char,
                    'tone': tone_info.tone,
                    'base': tone_info.base_char,
                    'position': len(result['tone_pattern'])
                })
                result['tone_statistics'][tone_info.tone] += 1
            elif char in self.special_chars:
                result['special_chars'].append({
                    'character': char,
                    'type': self.special_chars[char]['type'],
                    'base': self.special_chars[char]['base']
                })
        
        # Extract syllables (basic implementation)
        result['syllables'] = self._extract_syllables(text)
        
        return result
    
    def normalize_text(self, text: str) -> str:
        """
        Remove tone marks from text (for search/comparison)
        
        Args:
            text: Text with tone marks
            
        Returns:
            Text without tone marks
        """
        normalized = text
        
        # Replace tone marks with base characters
        for char, tone_info in self.tone_marks.items():
            normalized = normalized.replace(char, tone_info.base_char)
        
        # Handle special characters
        for char, char_info in self.special_chars.items():
            normalized = normalized.replace(char, char_info['base'])
        
        return normalized.lower()
    
    def add_tone_marks(self, text: str, tone_pattern: List[str]) -> str:
        """
        Add tone marks to unmarked text based on pattern
        
        Args:
            text: Text without tone marks
            tone_pattern: List of tone instructions ('high', 'mid', 'low')
            
        Returns:
            Text with tone marks applied
        """
        result = ""
        char_index = 0
        
        for char in text:
            if char.lower() in 'aeiouẹọ' and char_index < len(tone_pattern):
                tone = tone_pattern[char_index]
                marked_char = self._apply_tone(char, tone)
                result += marked_char
                char_index += 1
            else:
                result += char
        
        return result
    
    def get_pronunciation_guide(self, text: str) -> str:
        """
        Generate pronunciation guide for Yoruba text
        
        Args:
            text: Yoruba text with tone marks
            
        Returns:
            Pronunciation guide in IPA-like format
        """
        pronunciation_map = {
            # High tone vowels
            'á': 'á', 'é': 'é', 'ẹ́': 'ẹ́', 'í': 'í', 'ó': 'ó', 'ọ́': 'ọ́', 'ú': 'ú',
            # Low tone vowels  
            'à': 'à', 'è': 'è', 'ẹ̀': 'ẹ̀', 'ì': 'ì', 'ò': 'ò', 'ọ̀': 'ọ̀', 'ù': 'ù',
            # Mid tone vowels
            'ā': 'ā', 'ē': 'ē', 'ẹ̄': 'ẹ̄', 'ī': 'ī', 'ō': 'ō', 'ọ̄': 'ọ̄', 'ū': 'ū',
            # Consonants
            'ṣ': 'sh', 'gb': 'gbʰ'
        }
        
        result = ""
        for char in text:
            if char in pronunciation_map:
                result += pronunciation_map[char]
            else:
                result += char
        
        return result
    
    def detect_tone_errors(self, text: str) -> List[Dict[str, str]]:
        """
        Detect potential tone marking errors in text
        
        Args:
            text: Text to check
            
        Returns:
            List of potential errors with suggestions
        """
        errors = []
        
        # Check for common tone marking errors
        common_errors = [
            (r'a([´`¯])', r'\1a'),  # Wrong order of tone mark
            (r'e([´`¯])', r'\1e'),
            (r'i([´`¯])', r'\1i'),
            (r'o([´`¯])', r'\1o'),
            (r'u([´`¯])', r'\1u')
        ]
        
        for pattern, replacement in common_errors:
            matches = re.finditer(pattern, text)
            for match in matches:
                errors.append({
                    'type': 'wrong_tone_order',
                    'position': match.start(),
                    'found': match.group(),
                    'suggestion': replacement
                })
        
        # Check for missing tone marks on long vowels
        vowel_sequences = re.finditer(r'[aeiouẹọ]{2,}', text, re.IGNORECASE)
        for match in vowel_sequences:
            sequence = match.group()
            if not any(char in self.tone_marks for char in sequence):
                errors.append({
                    'type': 'missing_tone_marks',
                    'position': match.start(),
                    'found': sequence,
                    'suggestion': f'Consider adding tone marks to: {sequence}'
                })
        
        return errors
    
    def _extract_syllables(self, text: str) -> List[str]:
        """
        Extract syllables from Yoruba text (basic implementation)
        
        Args:
            text: Text to analyze
            
        Returns:
            List of syllables
        """
        # Basic syllable extraction based on vowel patterns
        syllable_pattern = r'[^aeiouẹọAEIOUẸỌ]*[aeiouẹọAEIOUẸỌ][^aeiouẹọAEIOUẸỌ]*'
        syllables = re.findall(syllable_pattern, text)
        return syllables
    
    def _apply_tone(self, char: str, tone: str) -> str:
        """Apply tone mark to a character"""
        tone_mapping = {
            'high': {'a': 'á', 'e': 'é', 'ẹ': 'ẹ́', 'i': 'í', 'o': 'ó', 'ọ': 'ọ́', 'u': 'ú'},
            'mid': {'a': 'ā', 'e': 'ē', 'ẹ': 'ẹ̄', 'i': 'ī', 'o': 'ō', 'ọ': 'ọ̄', 'u': 'ū'},
            'low': {'a': 'à', 'e': 'è', 'ẹ': 'ẹ̀', 'i': 'ì', 'o': 'ò', 'ọ': 'ọ̀', 'u': 'ù'}
        }
        
        return tone_mapping.get(tone, {}).get(char.lower(), char)


class TonePatternMatcher:
    """Matches and compares tone patterns between texts"""
    
    def __init__(self):
        self.analyzer = YorubaToneAnalyzer()
    
    def find_similar_patterns(self, 
                           query_text: str, 
                           corpus: List[str], 
                           threshold: float = 0.7) -> List[Dict[str, any]]:
        """
        Find texts with similar tone patterns
        
        Args:
            query_text: Text to match
            corpus: List of texts to search
            threshold: Similarity threshold
            
        Returns:
            List of matches with similarity scores
        """
        query_analysis = self.analyzer.analyze_text(query_text)
        query_pattern = [t['tone'] for t in query_analysis['tone_pattern']]
        
        matches = []
        for text in corpus:
            text_analysis = self.analyzer.analyze_text(text)
            text_pattern = [t['tone'] for t in text_analysis['tone_pattern']]
            
            similarity = self._calculate_pattern_similarity(query_pattern, text_pattern)
            
            if similarity >= threshold:
                matches.append({
                    'text': text,
                    'similarity': similarity,
                    'tone_pattern': text_pattern,
                    'analysis': text_analysis
                })
        
        return sorted(matches, key=lambda x: x['similarity'], reverse=True)
    
    def _calculate_pattern_similarity(self, pattern1: List[str], pattern2: List[str]) -> float:
        """Calculate similarity between two tone patterns"""
        if not pattern1 or not pattern2:
            return 0.0
        
        # Use dynamic programming for pattern alignment
        m, n = len(pattern1), len(pattern2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(m + 1):
            for j in range(n + 1):
                if i == 0:
                    dp[i][j] = j
                elif j == 0:
                    dp[i][j] = i
                elif pattern1[i-1] == pattern2[j-1]:
                    dp[i][j] = dp[i-1][j-1]
                else:
                    dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1])
        
        # Calculate similarity based on edit distance
        max_len = max(m, n)
        return (max_len - dp[m][n]) / max_len
