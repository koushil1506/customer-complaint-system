from typing import Dict, Any
from app.services.llm_service import llm_service

class SummaryAgent:
    """Specialized agent for executive summary generation & completeness audit."""

    async def summarize(self, product_name: str, batch_number: str, raw_text: str) -> Dict[str, Any]:
        context = {
            "product_name": product_name,
            "batch_number": batch_number,
            "raw_text": raw_text
        }
        fallback = {
            "summary": f"Customer reported quality defect regarding {product_name} (Batch {batch_number}). Prompt QA investigation recommended.",
            "confidence_score": 0.90,
            "key_findings": ["Product defect reported by user", "Batch details provided"],
            "completeness_score": 0.85,
            "missing_fields": []
        }
        return await llm_service.call_llm_json("summary.jinja2", context, fallback)

summary_agent = SummaryAgent()
