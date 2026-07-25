# 🎯 AI Product Engineer Interview Q&A Guide

This guide prepares you to present this architecture confidently during a technical AI Product Engineer interview.

---

## 1. Architectural System Overview

### Q: "Can you walk us through the high-level architecture of your system?"
**Answer**:
> "Certainly. The platform is designed as an enterprise micro-services ready application for pharmaceutical quality compliance. The frontend is a React 19 single-page application built with Redux Toolkit and Material UI. The backend is a FastAPI asynchronous Python service.
> 
> When a complaint is logged or uploaded, it passes through a 15-step LangGraph workflow. The graph orchestrates 9 specialized AI agents — each with a single responsibility (such as executive summarization, category classification, GxP risk rating, Ishikawa 6M root cause analysis, and FDA/EMA compliant CAPA generation).
> 
> Data persistence is handled via a normalized PostgreSQL database, but all database access is mediated through a Repository Pattern layer. Embeddings are generated for semantic similarity matching to detect historical duplicate complaints."

---

## 2. Key Technology Choices & Trade-offs

### Q: "Why did you choose FastAPI over Flask or Django?"
**Answer**:
> "FastAPI provides native `async/await` support, which is critical for handling non-blocking LLM calls and file processing. Furthermore, Pydantic integration enforces strict runtime schema validation and automatically generates OpenAPI documentation, reducing boilerplate."

### Q: "Why use LangGraph instead of standard sequential chains?"
**Answer**:
> "Standard chains become rigid and hard to maintain as AI workflows grow. LangGraph models the complaint pipeline as a formal state machine (`StateGraph`). Every node is an isolated function acting on a shared `ComplaintState`. This allows clear step logging, execution timeline recording, node-level error recovery, and seamless addition of conditional edges."

### Q: "Why separate AI Agents from the LangGraph workflow file?"
**Answer**:
> "To enforce the Single Responsibility Principle. Putting LLM prompt rendering, Groq API calling, and fallback parsing into a single 1,000-line workflow file creates tight coupling. By isolating agents into `SummaryAgent`, `RiskAgent`, `CAPAAgent`, etc., each agent can be unit tested and updated independently."

### Q: "Why use the Repository Pattern with SQLAlchemy?"
**Answer**:
> "Directly calling SQLAlchemy queries inside FastAPI route handlers or LangGraph nodes makes testing difficult and tightly couples business logic to database ORM methods. The Repository Pattern (`ComplaintRepository`, `AnalysisRepository`, etc.) provides a clean abstraction interface, allowing mock repositories during unit testing and abstracting database migration changes."

---

## 3. Handling AI Failures & Resilience

### Q: "How does the system handle LLM API rate limits, timeouts, or invalid JSON outputs?"
**Answer**:
> "We implement a 3-layer guardrail strategy:
> 1. **Structured Output Enforcement**: Prompts instruct the LLM to output valid JSON, and responses are sanitized using regex cleanups (````json ... ````).
> 2. **Fallback Mock Engine**: If the Groq API fails or the API key is missing, `LLMService` catches the exception and returns rule-based fallback predictions so the user's workflow is never blocked.
> 3. **Execution Timeline Instrumentation**: Each node logs its timestamp in `processing_timeline`, allowing QA administrators to pinpoint exact step latencies."

---

## 4. Common Interview Scenario Questions

### Q: "How would you scale this system to handle 100,000 complaints per day?"
**Answer**:
> "1. **Asynchronous Task Queues**: Move the LangGraph workflow execution from inline API requests to background worker pools using Celery or Redis Queues.
> 2. **Vector Database**: Migrate the cosine similarity search from Python in-memory vector calculations to `pgvector` or Pinecone for sub-millisecond similarity index queries.
> 3. **Database Read Replicas**: Separate database writes from analytical queries."
