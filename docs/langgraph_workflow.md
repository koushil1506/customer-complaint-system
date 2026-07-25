# LangGraph AI Workflow Specification

```mermaid
graph TD
    START([START]) --> OCR[ocr_node]
    OCR --> Cleaning[text_cleaning_node]
    Cleaning --> Validation[validation_node]
    Validation --> Embedding[embedding_generation_node]
    Embedding --> DuplicateSearch[duplicate_search_node]
    DuplicateSearch --> Summary[summary_node]
    Summary --> Classification[classification_node]
    Classification --> Severity[severity_node]
    Severity --> Risk[risk_assessment_node]
    Risk --> RootCause[root_cause_node]
    RootCause --> CAPA[capa_node]
    CAPA --> Completeness[completeness_check_node]
    Completeness --> Investigation[investigation_questions_node]
    Investigation --> StatusRec[status_recommendation_node]
    StatusRec --> END([END])
```

## Node Responsibilities
1. `ocr`: Text extraction from uploaded PDF / Image / Email files.
2. `cleaning`: Stripping control characters and formatting spaces.
3. `validation`: Mandatory field check.
4. `embedding_generation`: Vector embedding calculation.
5. `duplicate_search`: Cosine similarity matching.
6. `summarization`: Executive summary generation.
7. `classification`: Category & Severity tagger.
8. `risk_assessment`: GxP Quality Risk rating (ICH Q9).
9. `root_cause`: 6M Ishikawa analysis.
10. `capa`: Corrective and Preventive Action proposal.
11. `completeness_check`: Regulatory audit check.
12. `investigation_questions`: Targeted site checklist generator.
13. `status_recommendation`: Automated workflow state transition.
