# 🐳 Deployment & Docker Orchestration Guide

## Docker Compose Setup

The system is fully containerized using Docker Compose (`docker/docker-compose.yml`):

- **Service 1: `db`**
  - Image: `postgres:16-alpine`
  - Port: `5432:5432`
  - Volume: `postgres_data`

- **Service 2: `backend`**
  - Build Context: `Dockerfile.backend` (Python 3.11 slim + Poppler + Tesseract OCR)
  - Port: `8000:8000`
  - Command: `uvicorn app.main:app --host 0.0.0.0 --port 8000`

- **Service 3: `frontend`**
  - Build Context: `Dockerfile.frontend` (Multi-stage Node 20 build -> Nginx alpine)
  - Port: `80:80`

---

## Deployment Steps

```bash
# 1. Clone repository
git clone https://github.com/pharma-ai/customer-complaint-system.git
cd customer-complaint-system

# 2. Build and launch containers
docker-compose -f docker/docker-compose.yml up --build -d
```
