import logging
from typing import Dict, Any
from app.langgraph.state import ComplaintState
from app.langgraph.nodes import (
    ocr_node,
    text_cleaning_node,
    validation_node,
    embedding_generation_node,
    duplicate_search_node,
    summary_node,
    classification_node,
    risk_assessment_node,
    root_cause_node,
    capa_node,
    completeness_check_node,
    investigation_questions_node,
    status_recommendation_node
)

logger = logging.getLogger(__name__)

class FallbackStateGraph:
    """Pure-Python sequential graph runner when langgraph package is absent."""
    
    async def ainvoke(self, state: ComplaintState) -> ComplaintState:
        s = dict(state)
        # Execute 13 modular nodes sequentially
        s.update(ocr_node(s))
        s.update(text_cleaning_node(s))
        s.update(validation_node(s))
        s.update(embedding_generation_node(s))
        s.update(duplicate_search_node(s))
        s.update(await summary_node(s))
        s.update(await classification_node(s))
        s.update(await risk_assessment_node(s))
        s.update(await root_cause_node(s))
        s.update(await capa_node(s))
        s.update(completeness_check_node(s))
        s.update(await investigation_questions_node(s))
        s.update(status_recommendation_node(s))
        return s

def create_complaint_workflow():
    try:
        from langgraph.graph import StateGraph, START, END
        builder = StateGraph(ComplaintState)

        builder.add_node("ocr", ocr_node)
        builder.add_node("cleaning", text_cleaning_node)
        builder.add_node("validation", validation_node)
        builder.add_node("embedding_generation", embedding_generation_node)
        builder.add_node("duplicate_search", duplicate_search_node)
        builder.add_node("summarization", summary_node)
        builder.add_node("classification", classification_node)
        builder.add_node("risk_assessment", risk_assessment_node)
        builder.add_node("root_cause", root_cause_node)
        builder.add_node("capa", capa_node)
        builder.add_node("completeness_check", completeness_check_node)
        builder.add_node("investigation_questions", investigation_questions_node)
        builder.add_node("status_recommendation", status_recommendation_node)

        builder.add_edge(START, "ocr")
        builder.add_edge("ocr", "cleaning")
        builder.add_edge("cleaning", "validation")
        builder.add_edge("validation", "embedding_generation")
        builder.add_edge("embedding_generation", "duplicate_search")
        builder.add_edge("duplicate_search", "summarization")
        builder.add_edge("summarization", "classification")
        builder.add_edge("classification", "risk_assessment")
        builder.add_edge("risk_assessment", "root_cause")
        builder.add_edge("root_cause", "capa")
        builder.add_edge("capa", "completeness_check")
        builder.add_edge("completeness_check", "investigation_questions")
        builder.add_edge("investigation_questions", "status_recommendation")
        builder.add_edge("status_recommendation", END)

        logger.info("LangGraph compiled successfully.")
        return builder.compile()
    except ImportError:
        logger.info("langgraph package not installed. Utilizing FallbackStateGraph executor.")
        return FallbackStateGraph()

compiled_workflow = create_complaint_workflow()
