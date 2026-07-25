from typing import Dict, Any
from app.services.llm_service import llm_service

class ClassificationAgent:
    """Specialized agent for Category and Severity classification."""

    async def classify(self, clean_text: str) -> Dict[str, Any]:
        context = {"clean_text": clean_text}
        
        # Rule-based hint detection
        category_hint = "Packaging"
        severity_hint = "Major"
        text_lower = clean_text.lower()
        
        if any(w in text_lower for w in ["seal", "blister", "box", "leak", "cap", "bottle", "wrapper"]):
            category_hint = "Packaging"
        elif any(w in text_lower for w in ["label", "print", "expiry", "barcode"]):
            category_hint = "Labelling"
        elif any(w in text_lower for w in ["color", "particle", "foreign", "dirty", "black spot", "glass"]):
            category_hint = "Contamination"
            severity_hint = "Critical"
        elif any(w in text_lower for w in ["effect", "works", "ineffective", "potent", "dose"]):
            category_hint = "Efficacy"
            severity_hint = "Critical"
        elif any(w in text_lower for w in ["chip", "broken", "cracked", "powder", "tablet"]):
            category_hint = "Physical Defect"

        fallback = {
            "category": category_hint,
            "severity": severity_hint,
            "reasoning": f"Classified as {category_hint} with {severity_hint} severity based on quality defect keyword analysis.",
            "affected_fields": ["primary_packaging", "batch_record"]
        }
        return await llm_service.call_llm_json("classification.jinja2", context, fallback)

classification_agent = ClassificationAgent()
