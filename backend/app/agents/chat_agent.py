from typing import Dict, Any
from app.services.llm_service import llm_service

class ChatAgent:
    """Specialized agent for interactive Complaint AI Chat Assistant."""

    async def answer_question(self, complaint_data: Dict[str, Any], question: str) -> Dict[str, Any]:
        context = {
            "tracking_number": complaint_data.get("tracking_number", ""),
            "product_name": complaint_data.get("product_name", ""),
            "batch_number": complaint_data.get("batch_number", ""),
            "summary": complaint_data.get("summary", ""),
            "risk_level": complaint_data.get("risk_level", ""),
            "severity": complaint_data.get("severity", ""),
            "category": complaint_data.get("category", ""),
            "reasoning": complaint_data.get("reasoning", ""),
            "raw_text": complaint_data.get("raw_text", ""),
            "question": question
        }
        
        fallback_answer = (
            f"Based on complaint {complaint_data.get('tracking_number')} for product {complaint_data.get('product_name')}, "
            f"the risk was classified as {complaint_data.get('risk_level')} due to {complaint_data.get('severity')} severity "
            f"in the {complaint_data.get('category')} category. Immediate quarantine of batch {complaint_data.get('batch_number')} retention samples is recommended."
        )
        
        fallback = {
            "answer": fallback_answer,
            "suggested_followups": [
                "What specific CAPA actions are recommended for this batch?",
                "Are there any duplicate complaints logged for this product?"
            ]
        }
        return await llm_service.call_llm_json("chat.jinja2", context, fallback)

chat_agent = ChatAgent()
