import math
import logging
from typing import List, Tuple, Dict, Any, Optional

logger = logging.getLogger(__name__)

class EmbeddingService:
    """Calculates dense normalized vector representations and computes cosine similarity."""

    def __init__(self, dimension: int = 384):
        self.dimension = dimension

    def generate_embedding(self, text: str) -> List[float]:
        """Generates a normalized pseudo-semantic vector embedding from text."""
        cleaned = text.lower().replace("\n", " ")
        words = cleaned.split()
        
        # Build deterministic frequency-hash vector
        vector = [0.0] * self.dimension
        for word in words:
            for idx, char in enumerate(word):
                pos = (ord(char) * (idx + 1) * 31) % self.dimension
                vector[pos] += 1.0
                
        # Normalize vector to unit length
        magnitude = math.sqrt(sum(v * v for v in vector))
        if magnitude > 0:
            vector = [round(v / magnitude, 6) for v in vector]
        return vector

    def cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        if not vec1 or not vec2 or len(vec1) != len(vec2):
            return 0.0
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        mag1 = math.sqrt(sum(a * a for a in vec1))
        mag2 = math.sqrt(sum(b * b for b in vec2))
        if mag1 == 0 or mag2 == 0:
            return 0.0
        return round(dot_product / (mag1 * mag2), 4)

    def find_top_k_similar(
        self,
        target_vec: List[float],
        existing_embeddings: List[Tuple[int, str, List[float]]],
        top_k: int = 3,
        threshold: float = 0.70
    ) -> List[Dict[str, Any]]:
        matches = []
        for comp_id, tracking_number, vec in existing_embeddings:
            score = self.cosine_similarity(target_vec, vec)
            if score >= threshold:
                matches.append({
                    "complaint_id": comp_id,
                    "tracking_number": tracking_number,
                    "similarity_score": score,
                    "is_potential_duplicate": score >= 0.85
                })
        matches.sort(key=lambda x: x["similarity_score"], reverse=True)
        return matches[:top_k]

embedding_service = EmbeddingService()
