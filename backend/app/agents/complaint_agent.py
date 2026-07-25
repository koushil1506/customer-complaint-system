import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class ComplaintAgent:
    """Agent responsible for cleaning, sanitizing, and validating raw complaint input."""

    def clean_text(self, raw_text: str) -> str:
        if not raw_text:
            return ""
        # Remove non-standard control characters, normalize spaces
        lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
        return "\n".join(lines)

    def validate_complaint(self, product_name: str, batch_number: str, text: str) -> Dict[str, Any]:
        missing = []
        if not product_name or len(product_name.strip()) < 2:
            missing.append("product_name")
        if not batch_number or len(batch_number.strip()) < 2:
            missing.append("batch_number")
        if not text or len(text.strip()) < 10:
            missing.append("raw_text")

        is_valid = len(missing) == 0
        return {
            "is_valid": is_valid,
            "missing_fields": missing,
            "validation_score": 1.0 if is_valid else (1.0 - (len(missing) * 0.3))
        }

complaint_agent = ComplaintAgent()
