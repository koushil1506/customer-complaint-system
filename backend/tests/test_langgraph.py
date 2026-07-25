import pytest
from app.langgraph.workflow import compiled_workflow

@pytest.mark.asyncio
async def test_langgraph_full_workflow_execution():
    initial_state = {
        "complaint_id": 99,
        "product_name": "Test Product 500mg",
        "batch_number": "TEST-2026-99",
        "raw_text": "Blister card seal separation discovered upon receipt at clinic.",
        "existing_embeddings": [],
        "processing_timeline": {}
    }
    
    final_state = await compiled_workflow.ainvoke(initial_state)
    
    assert final_state["is_valid"] is True
    assert final_state["summary"] != ""
    assert final_state["category"] != ""
    assert final_state["risk_level"] in ["High", "Medium", "Low"]
    assert len(final_state["root_causes"]) > 0
    assert len(final_state["capa_recommendations"]) > 0
    assert len(final_state["investigation_questions"]) > 0
    assert "status_recommendation" in final_state
    assert "ocr" in final_state["processing_timeline"]
