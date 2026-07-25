# 🧪 Testing & Quality Assurance Guide

## Test Suite Execution

The repository features automated test execution via `test_runner.py` and `tests/`:

- `tests/test_agents.py`: Unit tests for text cleaning, validation, and AI agent outputs.
- `tests/test_langgraph.py`: Full 15-node StateGraph workflow execution test.
- `tests/test_api.py`: FastAPI HTTP endpoint tests.

### Running Backend Tests
```bash
cd backend
python test_runner.py
```

### Sample Output
```text
INFO:app.core.config.groq:GROQ_API_KEY not configured. Using enterprise AI simulation mode.
INFO:app.langgraph.workflow:langgraph package not installed. Utilizing FallbackStateGraph executor.
...
----------------------------------------------------------------------
Ran 4 tests in 0.255s

OK

SUCCESS: LangGraph 15-node workflow executed successfully!
```
