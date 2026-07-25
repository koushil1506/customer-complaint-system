from typing import Dict, Any
from app.services.llm_service import llm_service

class RiskAgent:
    """Specialized agent for GxP Quality Risk Management (ICH Q9)."""

    async def assess_risk(self, summary: str, category: str, severity: str) -> Dict[str, Any]:
        context = {
            "summary": summary,
            "category": category,
            "severity": severity
        }
        
        risk_level = "Medium"
        if severity == "Critical" or category in ["Contamination", "Efficacy"]:
            risk_level = "High"
        elif severity == "Minor" and category == "Packaging":
            risk_level = "Low"

        fallback = {
            "risk_level": risk_level,
            "reasoning": f"Assessed as {risk_level} Risk based on potential impact to patient health and regulatory compliance (ICH Q9 matrix).",
            "supporting_evidence": [
                f"Severity assigned as {severity}",
                f"Complaint Category: {category}"
            ]
        }
        return await llm_service.call_llm_json("risk.jinja2", context, fallback)

risk_agent = RiskAgent()
