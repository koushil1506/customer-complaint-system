# ⚙️ Backend Architecture Guide

## Overview
The backend is built with **Python 3.11** and **FastAPI**.

### Core Directories
- `app/api/v1/`: API endpoints (`auth`, `complaints`, `analysis`, `dashboard`, `notifications`, `chat`, `export`, `health`).
- `app/agents/`: 9 specialized single-responsibility agent classes.
- `app/core/`: Configuration settings, security JWT helpers, logging, and middleware.
- `app/langgraph/`: `ComplaintState` schema, 15 isolated execution nodes, and compiled graph workflow.
- `app/models/`: SQLAlchemy 2.0 async ORM data models.
- `app/prompts/v1/`: Jinja2 external prompt templates.
- `app/repositories/`: Repository pattern classes.
- `app/schemas/`: Pydantic V2 request and response DTOs.
- `app/services/`: OCR, Embedding, LLM, Complaint, Export, and Notification services.

---

## Request Lifecycle
1. Request hits `EnterpriseMiddleware` which assigns `X-Request-ID` and records latency.
2. Route handler verifies JWT authentication via `get_current_user` dependency.
3. Controller delegates business logic to `ComplaintService`.
4. Service triggers `compiled_workflow.ainvoke(initial_state)` running 15 LangGraph nodes.
5. Results are persisted via `ComplaintRepository` and `AnalysisRepository`.
6. Response is returned matching Pydantic response schemas.
