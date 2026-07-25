# 🎨 Frontend Architecture Guide

## Tech Stack
- **Framework**: React 19 (bootstrapped with Vite)
- **State Management**: Redux Toolkit (6 slices: `auth`, `complaints`, `dashboard`, `analysis`, `notifications`, `theme`)
- **UI Component Library**: Material UI v6 with custom enterprise theme
- **Typography**: Google Inter font
- **Routing**: React Router v6

---

## Page Structure
1. `/login`: JWT Authentication page with preset demo accounts.
2. `/dashboard`: Key metric cards, recent complaints table, category breakdown.
3. `/complaints`: Data table with search, pagination, multi-filter tabs, and CSV export.
4. `/complaints/:id`: Complaint details with 5 tabs (Overview, AI Analysis, Root Cause & CAPA, Investigation Checklist, Timeline & History) + `AIChatDrawer`.
5. `/upload`: Multi-file drag & drop, raw text input, live OCR preview, instant AI trigger.
6. `/analytics`: Monthly complaint trends, CAPA completion rate, top product metrics.
7. `/ai-insights`: Cross-complaint root cause clustering and model metrics.
8. `/notifications`: Alert center with unread count badges.
9. `/settings`: Groq model selector (`gemma2-9b-it` / `llama-3.3-70b-versatile`) and theme toggle.
10. `*`: 404 fallback page.
