# 🤖 Specialized AI Agents Specification

Each AI agent operates with a single responsibility under the Single Responsibility Principle:

| Agent | Module Path | Purpose | Prompt Template Used | Fallback Behavior |
|---|---|---|---|---|
| **ComplaintAgent** | `app/agents/complaint_agent.py` | Text cleaning & input validation | N/A (Rule-based) | Strips whitespace, returns missing fields |
| **SummaryAgent** | `app/agents/summary_agent.py` | Executive summarization | `summary.jinja2` | Generates summary from product/batch details |
| **ClassificationAgent** | `app/agents/classification_agent.py` | Category & Severity classification | `classification.jinja2` | Rule-based keyword matching |
| **RiskAgent** | `app/agents/risk_agent.py` | GxP Risk level rating | `risk.jinja2` | Severity matrix mapping (Critical -> High) |
| **DuplicateAgent** | `app/agents/duplicate_agent.py` | Similarity & duplicate detection | N/A (Vector cosine) | Cosine similarity evaluation against historical DB |
| **RootCauseAgent** | `app/agents/root_cause_agent.py` | 6M Ishikawa analysis | `root_cause.jinja2` | Default Machine/Material/Method factors |
| **CAPAAgent** | `app/agents/capa_agent.py` | Corrective/Preventive Action items | `capa.jinja2` | Standard quarantine & calibration actions |
| **InvestigationAgent** | `app/agents/investigation_agent.py` | Site inspection questions | `investigation.jinja2` | Standard 5-point QA checklist |
| **ChatAgent** | `app/agents/chat_agent.py` | In-context Ask AI Assistant | `chat.jinja2` | Formats context answer with follow-up suggestions |
