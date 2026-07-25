from datetime import datetime, timezone
import logging
from typing import Dict, Any, List, Tuple
from app.langgraph.state import ComplaintState
from app.services.ocr_service import ocr_service
from app.agents.complaint_agent import complaint_agent
from app.agents.summary_agent import summary_agent
from app.agents.classification_agent import classification_agent
from app.agents.risk_agent import risk_agent
from app.agents.duplicate_agent import duplicate_agent
from app.agents.root_cause_agent import root_cause_agent
from app.agents.capa_agent import capa_agent
from app.agents.investigation_agent import investigation_agent

logger = logging.getLogger(__name__)

def _get_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()

def ocr_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["ocr"] = _get_timestamp()
    
    file_bytes = state.get("file_bytes")
    filename = state.get("filename")
    if file_bytes and filename:
        extracted = ocr_service.extract_text_from_file(file_bytes, filename)
        raw = f"{state.get('raw_text', '')}\n{extracted}".strip()
    else:
        raw = state.get("raw_text", "")
        
    return {"raw_text": raw, "ocr_text": raw, "processing_timeline": timeline}

def text_cleaning_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["text_cleaning"] = _get_timestamp()
    clean = complaint_agent.clean_text(state.get("raw_text", ""))
    return {"clean_text": clean, "processing_timeline": timeline}

def validation_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["validation"] = _get_timestamp()
    res = complaint_agent.validate_complaint(
        state.get("product_name", ""),
        state.get("batch_number", ""),
        state.get("clean_text", "")
    )
    return {
        "is_valid": res["is_valid"],
        "validation_missing": res["missing_fields"],
        "processing_timeline": timeline
    }

def embedding_generation_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["embedding_generation"] = _get_timestamp()
    from app.services.embedding_service import embedding_service
    vec = embedding_service.generate_embedding(state.get("clean_text", ""))
    return {"embedding": vec, "processing_timeline": timeline}

def duplicate_search_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["duplicate_search"] = _get_timestamp()
    # Accept existing embeddings passed in state or default empty
    existing = state.get("existing_embeddings", [])
    dup_res = duplicate_agent.evaluate_duplicates(state.get("clean_text", ""), existing)
    return {
        "is_duplicate": dup_res["is_duplicate"],
        "duplicate_of_id": dup_res["duplicate_of_id"],
        "similarity_score": dup_res["similarity_score"],
        "similar_matches": dup_res["similar_matches"],
        "processing_timeline": timeline
    }

async def summary_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["summarization"] = _get_timestamp()
    sum_res = await summary_agent.summarize(
        state.get("product_name", ""),
        state.get("batch_number", ""),
        state.get("clean_text", "")
    )
    return {
        "summary": sum_res.get("summary", ""),
        "confidence_score": sum_res.get("confidence_score", 0.90),
        "completeness_score": sum_res.get("completeness_score", 0.85),
        "missing_fields": sum_res.get("missing_fields", []),
        "processing_timeline": timeline
    }

async def classification_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["classification"] = _get_timestamp()
    class_res = await classification_agent.classify(state.get("clean_text", ""))
    return {
        "category": class_res.get("category", "Other"),
        "severity": class_res.get("severity", "Major"),
        "reasoning": class_res.get("reasoning", ""),
        "affected_fields": class_res.get("affected_fields", []),
        "processing_timeline": timeline
    }

async def risk_assessment_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["risk_assessment"] = _get_timestamp()
    risk_res = await risk_agent.assess_risk(
        state.get("summary", ""),
        state.get("category", "Other"),
        state.get("severity", "Major")
    )
    return {
        "risk_level": risk_res.get("risk_level", "Medium"),
        "reasoning": f"{state.get('reasoning', '')} | Risk Reasoning: {risk_res.get('reasoning', '')}",
        "supporting_evidence": risk_res.get("supporting_evidence", []),
        "processing_timeline": timeline
    }

async def root_cause_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["root_cause"] = _get_timestamp()
    rc_res = await root_cause_agent.analyze_root_cause(
        state.get("clean_text", ""),
        state.get("category", ""),
        state.get("severity", "")
    )
    return {
        "root_causes": rc_res.get("root_causes", []),
        "processing_timeline": timeline
    }

async def capa_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["capa_recommendation"] = _get_timestamp()
    capa_res = await capa_agent.recommend_capa(
        state.get("product_name", ""),
        state.get("batch_number", ""),
        state.get("category", ""),
        state.get("summary", ""),
        state.get("root_causes", [])
    )
    return {
        "capa_recommendations": capa_res.get("capa_recommendations", []),
        "processing_timeline": timeline
    }

def completeness_check_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["completeness_check"] = _get_timestamp()
    # Ensure all required fields exist
    missing = state.get("missing_fields", [])
    score = 1.0 - (len(missing) * 0.15)
    return {
        "completeness_score": max(0.5, round(score, 2)),
        "processing_timeline": timeline
    }

async def investigation_questions_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["investigation_questions"] = _get_timestamp()
    inv_res = await investigation_agent.generate_questions(
        state.get("batch_number", ""),
        state.get("summary", ""),
        state.get("category", "")
    )
    return {
        "investigation_questions": inv_res.get("investigation_questions", []),
        "processing_timeline": timeline
    }

def status_recommendation_node(state: ComplaintState) -> ComplaintState:
    timeline = state.get("processing_timeline", {})
    timeline["status_recommendation"] = _get_timestamp()
    
    risk = state.get("risk_level", "Medium")
    if risk == "High":
        status_rec = "CAPA Required"
        actions = ["Issue immediate stock hold", "Form CAPA investigation committee", "Notify QA Director"]
    else:
        status_rec = "Under Investigation"
        actions = ["Perform retaining sample visual check", "Review line clearance logs"]
        
    return {
        "status_recommendation": status_rec,
        "suggested_next_actions": actions,
        "processing_timeline": timeline
    }
