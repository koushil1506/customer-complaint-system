from pydantic import BaseModel

class LangGraphConfig(BaseModel):
    max_iterations: int = 15
    recursion_limit: int = 25
    enable_node_logging: bool = True
    timeout_seconds: int = 60

langgraph_config = LangGraphConfig()
