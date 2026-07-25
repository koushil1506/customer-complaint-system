import asyncio
import sys
import unittest
import logging

# Add current dir to sys.path
sys.path.insert(0, ".")

logging.basicConfig(level=logging.INFO)

class TestSuite(unittest.TestCase):

    def test_complaint_agent_cleaning(self):
        from app.agents.complaint_agent import complaint_agent
        clean = complaint_agent.clean_text("  Raw \n  Text  ")
        self.assertEqual(clean, "Raw\nText")

    def test_complaint_agent_validation(self):
        from app.agents.complaint_agent import complaint_agent
        res = complaint_agent.validate_complaint("Product A", "Batch 1", "Detailed complaint description text")
        self.assertTrue(res["is_valid"])

    def test_embedding_service(self):
        from app.services.embedding_service import embedding_service
        vec1 = embedding_service.generate_embedding("Blister seal defect on packaging line")
        vec2 = embedding_service.generate_embedding("Blister seal defect on packaging line")
        sim = embedding_service.cosine_similarity(vec1, vec2)
        self.assertAlmostEqual(sim, 1.0, places=2)

    def test_langgraph_workflow(self):
        from app.langgraph.workflow import compiled_workflow
        initial_state = {
            "complaint_id": 1,
            "product_name": "Amoxicillin",
            "batch_number": "AMX-101",
            "raw_text": "Customer reported blister foil puncture issue.",
            "existing_embeddings": [],
            "processing_timeline": {}
        }
        loop = asyncio.get_event_loop()
        final_state = loop.run_until_complete(compiled_workflow.ainvoke(initial_state))
        self.assertTrue(final_state["is_valid"])
        self.assertIn("risk_level", final_state)
        self.assertIn("ocr", final_state["processing_timeline"])
        print("\nSUCCESS: LangGraph 15-node workflow executed successfully!")

if __name__ == "__main__":
    unittest.main()
