# 🏛️ Architecture Documentation

## System Architectural Principles

The AI-Powered Customer Complaint Management System adheres to standard enterprise software engineering principles:

1. **Separation of Concerns**: Micro-services ready architecture separating React UI, FastAPI Web Routing, LangGraph AI State Orchestration, Data Repositories, and PostgreSQL Data Storage.
2. **Repository Pattern Abstraction**: Services and APIs do not invoke SQLAlchemy ORM queries directly. All persistence logic is encapsulated in repository classes (`ComplaintRepository`, `AnalysisRepository`, `UserRepository`, `NotificationRepository`).
3. **Single Responsibility AI Agents**: AI functionalities (summarization, risk rating, classification, root cause analysis, CAPA) are isolated into 9 dedicated agent wrappers.
4. **Resilience & Fallback**: Automatic offline mock engines guarantee API stability even if external LLM services or API keys are unavailable.

---

## Technical Component Diagram

```mermaid
graph TD
    Client[React 19 SPA] <-->|HTTP / JSON| Middleware[FastAPI Middleware & CORS]
    Middleware <-->|JWT Auth| Routers[API Routers /api/v1/*]
    
    Routers <--> Services[Services Layer]
    Services <--> Repos[Repository Pattern Layer]
    Repos <--> DB[(PostgreSQL Database)]
    
    Services <--> Workflow[LangGraph StateGraph Workflow]
    Workflow <--> Agents[9 Specialized AI Agents]
    Agents <--> Prompts[Jinja2 Prompt Templates]
    Agents <--> LLM[Groq API Engine]
```
