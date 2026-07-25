# API Specification

## Authentication Endpoints
- `POST /api/v1/auth/login`: Authenticate user & return JWT tokens.
- `POST /api/v1/auth/refresh`: Refresh access token.
- `GET /api/v1/auth/me`: Get current user details.

## Complaint Management
- `GET /api/v1/complaints`: List complaints with pagination, search, & multi-filter.
- `POST /api/v1/complaints`: Upload & create complaint, triggers 15-node LangGraph execution.
- `GET /api/v1/complaints/{id}`: Fetch detailed complaint record with AI analysis & history.
- `PUT /api/v1/complaints/{id}`: Update complaint metadata or status.
- `DELETE /api/v1/complaints/{id}`: Delete complaint record.
- `POST /api/v1/complaints/{id}/comments`: Post user comment.

## AI & Analytics
- `POST /api/v1/analyze/{id}`: Re-trigger AI analysis workflow.
- `GET /api/v1/dashboard`: Fetch key metrics, recent complaints, & category distribution.
- `GET /api/v1/analytics`: Fetch trend metrics, CAPA completion rate, & top product complaints.
- `POST /api/v1/chat`: Interactive Ask AI Assistant query for specific complaint context.

## Export & Health
- `GET /api/v1/export/csv`: Export complaints CSV.
- `GET /api/v1/export/excel`: Export complaints Excel.
- `GET /api/v1/export/pdf/{id}`: Export single complaint PDF report.
- `GET /health`: System health check.
- `GET /ready`: System readiness check.
- `GET /version`: System version information.
