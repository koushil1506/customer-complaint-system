# 🗄️ Database Architecture & ER Documentation

## Relational Schema

```mermaid
erDiagram
    users ||--o{ complaints : "created_by / assigned_to"
    users ||--o{ complaint_comments : "user_id"
    users ||--o{ notifications : "user_id"
    
    complaints ||--o| complaint_ai_analyses : "complaint_id"
    complaints ||--o{ complaint_attachments : "complaint_id"
    complaints ||--o{ complaint_history : "complaint_id"
    complaints ||--o{ complaint_comments : "complaint_id"
    
    users {
        int id PK
        string email UK
        string hashed_password
        string full_name
        string role
    }
    
    complaints {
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
    }
    
    complaint_ai_analyses {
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

## Tables & Indexes
- `users`: Indexed on `id`, `email`.
- `complaints`: Indexed on `id`, `tracking_number`, `status`, `created_at`.
- `complaint_attachments`: Foreign key to `complaints.id`.
- `complaint_ai_analyses`: Foreign key to `complaints.id` (Unique).
- `audit_logs`: Indexed on `action`, `timestamp`.
