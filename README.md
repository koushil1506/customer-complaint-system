# 💊 AI-Powered Customer Complaint Management System (Pharmaceutical Manufacturing)

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/pharma-ai/customer-complaint-system)
[![Python Version](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com/)
[![React Version](https://img.shields.io/badge/React-19.0-61dafb.svg)](https://react.dev/)
[![LangGraph](https://img.shields.io/badge/LangGraph-15--Node--Workflow-orange.svg)](https://langchain-ai.github.io/langgraph/)
[![Groq API](https://img.shields.io/badge/Groq%20LLM-gemma2--9b--it-purple.svg)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An enterprise-grade, production-quality AI-Powered Customer Complaint Management platform tailored specifically for the **Pharmaceutical Manufacturing** industry. Built with a clean micro-services capable architecture using **FastAPI** on the backend, **React 19 + Redux Toolkit + Material UI** on the frontend, **PostgreSQL** for persistence, and **LangGraph** orchestrating 15 multi-step specialized AI agents using the **Groq API** (`gemma2-9b-it` / `llama-3.3-70b-versatile`).

---

## 🌟 Key Feature Highlights

- **15-Step LangGraph AI Pipeline**:
  `OCR` ➔ `Text Cleaning` ➔ `Validation` ➔ `Embedding` ➔ `Duplicate Search` ➔ `Summary` ➔ `Classification` ➔ `Severity` ➔ `Risk` ➔ `Root Cause` ➔ `CAPA` ➔ `Completeness Check` ➔ `Investigation Questions` ➔ `Status Recommendation` ➔ `Notification`.
- **Specialized AI Agents Layer**: 9 isolated single-responsibility agents (`SummaryAgent`, `ClassificationAgent`, `RiskAgent`, `DuplicateAgent`, `RootCauseAgent`, `CAPAAgent`, `InvestigationAgent`, `ChatAgent`, `ComplaintAgent`).
- **Semantic Embedding & Duplicate Detection**: Dense 384-dimensional vector calculations with cosine similarity matching to flag historical duplicate complaints.
- **Repository Pattern Architecture**: Decoupled database queries using generic `BaseRepository` and model repositories (`ComplaintRepository`, `AnalysisRepository`, `UserRepository`, `NotificationRepository`).
- **Prompt Versioning**: Externalized, versioned Jinja2 prompt templates under `backend/app/prompts/v1/`.
- **AI Explainability & Timeline**: Full transparency with GxP risk matrix reasoning (ICH Q9), confidence scores, Ishikawa 6M root cause probabilities, affected fields, and node step execution timestamps.
- **Interactive Ask AI Drawer**: In-context RAG assistant inside complaint details.
- **Security & Audit Guardrails**: JWT RBAC (`Admin`, `QA Manager`, `Operator`), file upload ceiling (15MB), security response headers, and complete audit trail.

---

## 📸 Screenshots & Video Walkthrough

| Executive Quality Dashboard | Complaint AI Analysis & CAPA |
|:---:|:---:|
| ![Dashboard Screenshot](docs/assets/dashboard_preview.png) | ![Complaint Details Screenshot](docs/assets/details_preview.png) |

| Multi-File Drag & Drop Upload | LangGraph Execution Timeline |
|:---:|:---:|
| ![Upload Screenshot](docs/assets/upload_preview.png) | ![Timeline Screenshot](docs/assets/timeline_preview.png) |

---

## 🏗️ System Architecture

```mermaid
graph TD
    User[Client Browser / React 19 SPA] <-->|REST / JWT / Axios| API[FastAPI Enterprise Backend]
    
    subgraph Backend Services
        API --> AuthDep[JWT RBAC Dependencies]
        API --> Repos[Repository Pattern Layer]
        API --> Services[OCR & Embedding Services]
        API --> Workflow[LangGraph Orchestration Graph]
    end

    subgraph Data & AI
        Repos <-->|SQLAlchemy 2.0 Async| DB[(PostgreSQL Database)]
        Workflow <-->|Jinja2 Prompts| Agents[9 Specialized AI Agents]
        Agents <-->|Groq SDK| Groq[Groq LLM Engine]
    end
```

---

## 📊 Project Statistics

- **React Components**: 18
- **Redux Slices**: 6 (`auth`, `complaints`, `dashboard`, `analysis`, `notifications`, `theme`)
- **FastAPI Routes**: 18 endpoints
- **LangGraph Nodes**: 15 isolated execution nodes
- **Specialized AI Agents**: 9 agent classes
- **Database Tables**: 8 normalized PostgreSQL models
- **Repository Classes**: 5 repositories
- **Prompt Templates**: 8 Jinja2 templates
- **Docker Services**: 3 containers (`db`, `backend`, `frontend`)

---

## 🛠️ Quick Start (Docker Compose)

1. Clone the repository:
   ```bash
   git clone https://github.com/pharma-ai/customer-complaint-system.git
   cd customer-complaint-system
   ```

2. Configure environment variables (Optional, offline mock fallback is built-in):
   ```bash
   export GROQ_API_KEY="your_groq_api_key_here"
   ```

3. Launch with Docker Compose:
   ```bash
   docker-compose -f docker/docker-compose.yml up --build
   ```

4. Access the web applications:
   - **Frontend App**: `http://localhost:5173` or `http://localhost`
   - **Swagger OpenAPI**: `http://localhost:8000/docs`

---

## 🔑 Demo Login Accounts

| Role | Email | Password |
|---|---|---|
| **QA Manager** | `qa@pharma.com` | `QaManager@123` |
| **Admin** | `admin@pharma.com` | `Admin@123` |
| **Operator** | `operator@pharma.com` | `Operator@123` |

---

## 🧪 Testing

Execute backend test runner:
```bash
cd backend
python test_runner.py
```

---

## 📚 Comprehensive Documentation

For deep technical walkthroughs, see the [`docs/`](docs/) directory:
- 📑 [Architecture Documentation](docs/Architecture.md)
- ⚙️ [Backend Engine Guide](docs/Backend.md)
- 🎨 [Frontend Architecture Guide](docs/Frontend.md)
- 🗄️ [Database Schema & ER Diagrams](docs/Database.md)
- 🔄 [LangGraph Workflow Specification](docs/LangGraph.md)
- 🤖 [Specialized AI Agents Guide](docs/AI-Agents.md)
- 🌐 [API Specification](docs/API.md)
- 🔒 [Security Audit Report](docs/Security.md)
- 🐳 [Deployment & Docker Guide](docs/Deployment.md)
- 🎯 [Interview Q&A Guide](docs/interview.md)
- 🎬 [Live Interview Demo Script](docs/demo.md)

---

## 📄 License & Acknowledgements

Distributed under the MIT License. Built with FastAPI, LangGraph, Groq, and React.
