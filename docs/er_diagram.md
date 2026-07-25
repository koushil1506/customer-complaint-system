# Database ER Diagram

```mermaid
erDiagram
    Users ||--o{ Complaints : "creates / assigned"
    Users ||--o{ ComplaintComments : "authors"
    Users ||--o{ Notifications : "receives"
    Users ||--o{ AuditLogs : "triggers"
    
    Complaints ||--o| ComplaintAIAnalyses : "has"
    Complaints ||--o{ ComplaintAttachments : "contains"
    Complaints ||--o{ ComplaintHistory : "records"
    Complaints ||--o{ ComplaintComments : "contains"
    
    Complaints {
        int id PK
        string tracking_number UK
        string title
        string product_name
        string batch_number
        string status
        string severity
        string risk_level
        string category
        text raw_text
        json embedding
        int created_by_id FK
        int assigned_to_id FK
    }
    
    ComplaintAIAnalyses {
        int id PK
        int complaint_id FK
        text summary
        float confidence_score
        string detected_category
        string predicted_severity
        string predicted_risk
        boolean is_duplicate
        json root_causes
        json capa_recommendations
        json investigation_questions
        json processing_timeline
    }
```
