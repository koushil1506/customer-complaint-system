# 🔄 LangGraph Workflow Specification

## Workflow Architecture

```mermaid
graph TD
    START([START]) --> OCR[1. ocr_node]
    OCR --> Cleaning[2. text_cleaning_node]
    Cleaning --> Validation[3. validation_node]
    Validation --> Embedding[4. embedding_generation_node]
    Embedding --> DuplicateSearch[5. duplicate_search_node]
    DuplicateSearch --> Summary[6. summary_node]
    Summary --> Classification[7. classification_node]
    Classification --> Risk[8. risk_assessment_node]
    Risk --> RootCause[9. root_cause_node]
    RootCause --> CAPA[10. capa_node]
    CAPA --> Completeness[11. completeness_check_node]
    Completeness --> Investigation[12. investigation_questions_node]
    Investigation --> StatusRec[13. status_recommendation_node]
    StatusRec --> END([END])
```

## Node Execution Sequence
1. `ocr`: Text extraction using PyMuPDF / pdfplumber / pytesseract.
2. `cleaning`: Stripping control characters and extra whitespace.
3. `validation`: Checking required fields (`product_name`, `batch_number`, text length).
4. `embedding_generation`: Generating 384-dimensional vector embedding.
5. `duplicate_search`: Cosine similarity matching against historical complaint vectors.
6. `summarization`: Executive summary generation via `SummaryAgent`.
7. `classification`: Category & Severity tagger via `ClassificationAgent`.
8. `risk_assessment`: GxP Quality Risk matrix (ICH Q9) via `RiskAgent`.
9. `root_cause`: 6M Ishikawa root cause analysis via `RootCauseAgent`.
10. `capa`: Corrective and Preventive Action recommendations via `CAPAAgent`.
11. `completeness_check`: Audit score evaluation.
12. `investigation_questions`: Site inspection questions generator via `InvestigationAgent`.
13. `status_recommendation`: Automated workflow status assignment (`CAPA Required` vs `Under Investigation`).
