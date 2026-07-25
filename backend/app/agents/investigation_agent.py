from typing import Dict, Any
from app.services.llm_service import llm_service

class InvestigationAgent:
    """Specialized agent for generating site inspection & investigation questions."""

    async def generate_questions(self, batch_number: str, summary: str, category: str) -> Dict[str, Any]:
        context = {
            "batch_number": batch_number,
            "summary": summary,
            "category": category
        }
        fallback = {
            "investigation_questions": [
                f"Were any environmental temperature or humidity excursions logged during batch {batch_number} processing?",
                f"What were the in-process seal integrity testing logs recorded for batch {batch_number}?",
                "Were there any machine line clearance or equipment changeovers prior to this batch run?",
                "Have retention samples from the same lot been visually inspected by QA?",
                "Are there any open deviation reports associated with raw material supplies for this batch?"
            ]
        }
        return await llm_service.call_llm_json("investigation.jinja2", context, fallback)

investigation_agent = InvestigationAgent()
