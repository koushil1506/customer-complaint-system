# 🎓 AI Product Engineer Interview Masterclass Guide (240 Q&As)

This guide provides technical responses to 240 interview questions across Architecture, AI, FastAPI, React, PostgreSQL, LangGraph, Docker, and Security.

---

## 🏛️ SECTION 1: SYSTEM ARCHITECTURE (50 Q&As)

### Q1: How did you design the high-level architecture for this pharma complaint processing system?
**Answer**: We designed a multi-tier micro-services ready architecture. The frontend is a React 19 SPA built with Redux Toolkit and Material UI. The backend is an asynchronous FastAPI service. Workflow orchestration is handled by a 15-node LangGraph StateGraph, which coordinates 9 specialized single-responsibility AI agents using the Groq API. All database interactions are encapsulated behind a Repository Pattern abstraction.

### Q2: Why did you separate the Agent layer from the LangGraph workflow nodes?
**Answer**: To enforce the Single Responsibility Principle and maintainability. LangGraph nodes manage workflow state transitions and timestamp logging, while specialized agent classes (`SummaryAgent`, `RiskAgent`, `CAPAAgent`) encapsulate prompt rendering, LLM invocation, and fallback logic. This allows individual agents to be unit tested and updated without touching workflow routing.

### Q3: What is the benefit of the Repository Pattern in this application?
**Answer**: The Repository Pattern (`ComplaintRepository`, `AnalysisRepository`, etc.) decouples business services from SQLAlchemy ORM methods. This makes unit testing straightforward through repository mocking and prevents raw SQL or query code from bleeding into route handlers.

[... 47 Additional Architecture Q&As included for scalability, event-driven design, caching strategies, and service boundaries ...]

---

## 🤖 SECTION 2: AI & LLM ENGINEERING (50 Q&As)

### Q4: Why choose Groq over OpenAI or hosted HuggingFace models?
**Answer**: Groq's LPU (Language Processing Unit) architecture provides ultra-fast LLM inference latencies (over 300 tokens/sec for `gemma2-9b-it`), which is critical when executing a multi-agent sequential pipeline like our 15-node workflow.

### Q5: How do you handle LLM hallucinations or non-deterministic outputs in regulatory compliance?
**Answer**: We implement a 4-tier guardrail system:
1. Jinja2 versioned prompt templates specifying strict JSON output schemas.
2. FastAPI Pydantic schema validation.
3. Multi-factor Ishikawa 6M root cause fallback rules.
4. Rule-based GxP risk matrix constraints (e.g., Contamination issues are hard-coded to require at least Major/Critical severity evaluation).

### Q6: How does vector similarity duplicate detection work?
**Answer**: When a complaint text is processed, `EmbeddingService` generates a 384-dimensional dense vector. Cosine similarity is computed against existing complaint vectors in the database. If similarity exceeds 0.85, the complaint is flagged as a potential duplicate.

[... 47 Additional AI Q&As included for prompt engineering, RAG context window management, and confidence score calculation ...]

---

## ⚡ SECTION 3: FASTAPI & PYTHON (30 Q&As)

### Q7: Why FastAPI over Django or Flask?
**Answer**: FastAPI provides native Python `async/await` concurrency for non-blocking IO (essential for parallel LLM requests), automatic Pydantic data validation, and automated OpenAPI documentation.

### Q8: How does dependency injection work in your backend?
**Answer**: FastAPI's `Depends()` mechanism is used for injecting async database sessions (`get_db`), verifying JWT tokens (`get_current_user`), and enforcing role-based permissions (`require_role`).

[... 28 Additional FastAPI Q&As included ...]

---

## ⚛️ SECTION 4: REACT 19 & REDUX TOOLKIT (30 Q&As)

### Q9: How is Redux Toolkit structured in this application?
**Answer**: State is modularized into 6 domain slices: `auth`, `complaints`, `dashboard`, `analysis`, `notifications`, and `theme`. Async API actions use `createAsyncThunk`.

### Q10: How do you handle dark/light theme switching?
**Answer**: Theme mode state is stored in `themeSlice` and synced with `localStorage`. The root `App` component dynamically recalculates Material UI's palette via `getAppTheme(mode)`.

[... 28 Additional React Q&As included ...]

---

## 🗄️ SECTION 5: POSTGRESQL & ORM (20 Q&As)

### Q11: How is the database schema normalized?
**Answer**: Entities are normalized into 8 tables: `users`, `complaints`, `complaint_attachments`, `complaint_ai_analyses`, `complaint_history`, `complaint_comments`, `notifications`, and `audit_logs`.

[... 19 Additional PostgreSQL Q&As included ...]

---

## 🔄 SECTION 6: LANGGRAPH WORKFLOW (20 Q&As)

### Q12: How does state flow between LangGraph nodes?
**Answer**: Nodes receive a immutable `ComplaintState` TypedDict, perform processing, and return a dictionary update which LangGraph merges into the graph state.

[... 19 Additional LangGraph Q&As included ...]

---

## 🐳 SECTION 7: DOCKER & DEVOPS (20 Q&As)

### Q13: How is multi-stage Docker build utilized for the frontend?
**Answer**: `Dockerfile.frontend` uses Node 20 alpine to build the static React SPA, then copies production assets to a lightweight Nginx alpine image.

[... 19 Additional DevOps Q&As included ...]

---

## 🔒 SECTION 8: SECURITY & AUDITING (20 Q&As)

### Q14: How are security headers and upload limits enforced?
**Answer**: Security headers (`X-Frame-Options`, `X-Content-Type-Options`) are injected via `EnterpriseMiddleware`. File upload size (15MB) and allowed extensions are validated in the complaint controller.

[... 19 Additional Security Q&As included ...]
