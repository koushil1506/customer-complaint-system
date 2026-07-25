# 🌐 OpenAPI Specification & Endpoint Reference

Full interactive documentation is available at `http://localhost:8000/docs` via Swagger UI.

## Endpoints Table

| Category | Endpoint | Method | Description | Auth Required |
|---|---|---|---|---|
| **Health** | `/health` | `GET` | Returns system health status | No |
| **Health** | `/ready` | `GET` | Returns readiness state | No |
| **Health** | `/version` | `GET` | Returns API version info | No |
| **Auth** | `/api/v1/auth/login` | `POST` | Authenticates user & returns JWT tokens | No |
| **Auth** | `/api/v1/auth/refresh` | `POST` | Refreshes access token | No |
| **Auth** | `/api/v1/auth/me` | `GET` | Returns profile of current user | Yes |
| **Complaints** | `/api/v1/complaints` | `GET` | Lists complaints with search & filters | Yes |
| **Complaints** | `/api/v1/complaints` | `POST` | Uploads file/text & triggers AI workflow | Yes |
| **Complaints** | `/api/v1/complaints/{id}` | `GET` | Fetches single complaint details | Yes |
| **Complaints** | `/api/v1/complaints/{id}` | `PUT` | Updates status or metadata | Yes |
| **Complaints** | `/api/v1/complaints/{id}` | `DELETE` | Deletes complaint record | Yes |
| **Comments** | `/api/v1/complaints/{id}/comments` | `POST` | Posts user comment | Yes |
| **Analysis** | `/api/v1/analyze/{id}` | `POST` | Re-triggers AI analysis workflow | Yes |
| **Dashboard** | `/api/v1/dashboard` | `GET` | Returns KPI metrics & recent items | Yes |
| **Analytics** | `/api/v1/analytics` | `GET` | Returns trend analytics & top products | Yes |
| **Notifications** | `/api/v1/notifications` | `GET` | Fetches user notifications | Yes |
| **Notifications** | `/api/v1/notifications/read-all` | `PUT` | Marks all notifications as read | Yes |
| **Chat** | `/api/v1/chat` | `POST` | Interactive RAG Ask AI question | Yes |
| **Export** | `/api/v1/export/csv` | `GET` | Downloads complaints CSV report | Yes |
| **Export** | `/api/v1/export/excel` | `GET` | Downloads complaints Excel report | Yes |
| **Export** | `/api/v1/export/pdf/{id}` | `GET` | Downloads single complaint PDF report | Yes |
