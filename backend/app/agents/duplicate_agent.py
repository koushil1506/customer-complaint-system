from typing import List, Tuple, Dict, Any
from app.services.embedding_service import embedding_service

class DuplicateAgent:
    """Specialized agent for duplicate detection using vector embeddings."""

    def evaluate_duplicates(
        self,
        raw_text: str,
        existing_embeddings: List[Tuple[int, str, List[float]]]
    ) -> Dict[str, Any]:
        target_vec = embedding_service.generate_embedding(raw_text)
        similar_matches = embedding_service.find_top_k_similar(target_vec, existing_embeddings, top_k=3, threshold=0.70)
        
        is_dup = len(similar_matches) > 0 and similar_matches[0]["similarity_score"] >= 0.85
        duplicate_of_id = similar_matches[0]["complaint_id"] if is_dup else None
        top_score = similar_matches[0]["similarity_score"] if len(similar_matches) > 0 else 0.0
        
        return {
            "embedding": target_vec,
            "is_duplicate": is_dup,
            "duplicate_of_id": duplicate_of_id,
            "similarity_score": top_score,
            "similar_matches": similar_matches
        }

duplicate_agent = DuplicateAgent()
