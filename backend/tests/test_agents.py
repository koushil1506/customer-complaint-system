import pytest
from app.agents.complaint_agent import complaint_agent
from app.agents.classification_agent import classification_agent
from app.agents.risk_agent import risk_agent

def test_complaint_agent_text_cleaning():
    raw = "  Customer report \n\n  Seal leak on blister  "
    clean = complaint_agent.clean_text(raw)
    assert clean == "Customer report\nSeal leak on blister"

def test_complaint_agent_validation():
    res = complaint_agent.validate_complaint("Amoxicillin", "B-100", "Valid description of seal damage")
    assert res["is_valid"] is True
    assert len(res["missing_fields"]) == 0

@pytest.mark.asyncio
async def test_classification_agent():
    res = await classification_agent.classify("Dark black particle in injection vial")
    assert res["category"] in ["Contamination", "Physical Defect", "Packaging", "Other"]
    assert res["severity"] in ["Critical", "Major", "Minor"]

@pytest.mark.asyncio
async def test_risk_agent():
    res = await risk_agent.assess_risk("Summary text", "Contamination", "Critical")
    assert res["risk_level"] in ["High", "Medium", "Low"]
