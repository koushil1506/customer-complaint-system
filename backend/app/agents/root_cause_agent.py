from typing import Dict, Any
from app.services.llm_service import llm_service

class RootCauseAgent:
    """Specialized agent for 6M Root Cause Analysis."""

    async def analyze_root_cause(self, clean_text: str, category: str, severity: str) -> Dict[str, Any]:
        context = {
            "clean_text": clean_text,
            "category": category,
            "severity": severity
        }
        fallback = {
            "root_causes": [
                {
                    "factor": "Machine",
                    "cause": f"Potential calibration drift or mechanical wear on manufacturing equipment associated with {category}.",
                    "probability": "High"
                },
                {
                    "factor": "Material",
                    "cause": "Variation in incoming packaging or raw material lot specifications.",
                    "probability": "Medium"
                },
                {
                    "factor": "Method",
                    "cause": "Inadequate operating procedure parameters or speed setting during shift run.",
                    "probability": "Medium"
                }
            ]
        }
        return await llm_service.call_llm_json("root_cause.jinja2", context, fallback)

root_cause_agent = RootCauseAgent()
