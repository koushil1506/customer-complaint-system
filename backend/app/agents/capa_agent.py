from typing import Dict, Any, List
from app.services.llm_service import llm_service

class CAPAAgent:
    """Specialized agent for Corrective and Preventive Actions (CAPA) formulation."""

    async def recommend_capa(self, product_name: str, batch_number: str, category: str, summary: str, root_causes: List[Any]) -> Dict[str, Any]:
        context = {
            "product_name": product_name,
            "batch_number": batch_number,
            "category": category,
            "summary": summary,
            "root_causes": root_causes
        }
        fallback = {
            "capa_recommendations": [
                {
                    "type": "Corrective Action",
                    "action": f"Immediate quarantine and visual inspection of retention samples for batch {batch_number}.",
                    "owner_role": "QA Inspection Manager",
                    "target_days": 3
                },
                {
                    "type": "Preventive Action",
                    "action": f"Conduct preventative maintenance calibration on line machinery and update SOP for {category}.",
                    "owner_role": "Lead Maintenance Engineer",
                    "target_days": 14
                }
            ]
        }
        return await llm_service.call_llm_json("capa.jinja2", context, fallback)

capa_agent = CAPAAgent()
