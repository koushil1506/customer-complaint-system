# 🔒 Security Audit Report

## 1. Authentication & JWT Security
- **Algorithm**: `HS256` signed JWT tokens.
- **Expiration**: Short-lived access tokens (24h) and refresh tokens (7d).
- **Password Hashing**: Bcrypt salted hashing via `passlib.context.CryptContext`.

## 2. Authorization & RBAC
- **Role Permissions**: `Admin`, `QA Manager`, `Operator`. Enforced in route dependencies (`require_role`).

## 3. Data Protection & Sanitization
- **SQL Injection Prevention**: Parameterized async SQLAlchemy 2.0 ORM queries.
- **XSS Prevention**: Strict Pydantic V2 schema validation and sanitized rendering.
- **Upload File Security**: Allowed MIME extension white-listing (`.pdf`, `.png`, `.jpg`, `.jpeg`, `.txt`, `.eml`, `.msg`) and max upload ceiling (15MB).

## 4. Security Headers
- `X-Request-ID`: Generated for tracing.
- `X-Content-Type-Options`: `nosniff`.
- `X-Frame-Options`: `DENY`.
- `X-XSS-Protection`: `1; mode=block`.

## 5. Audit Trail Logging
- Action events (`Login`, `Complaint Created`, `AI Analysis`, `Status Change`, `Export`) are persisted in `audit_logs` with user ID and timestamp.
