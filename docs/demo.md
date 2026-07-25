# 🎬 10-15 Minute Live Interview Demo Script

Follow this step-by-step walkthrough script during an interview or live presentation.

---

## 🕒 Minute 0–2: Introduction & Authentication

1. Open `http://localhost:5173`.
2. Present the Login Screen:
   - *"We begin at the secure JWT Login interface featuring preset roles for QA Managers, Admins, and Operators."*
3. Click the **QA Manager** quick preset button (`qa@pharma.com`).
4. Click **Sign In to Workspace**.

---

## 🕒 Minute 2–5: Quality Assurance Dashboard

1. Walk through the Dashboard KPIs:
   - *"Here we see real-time metrics: Total Complaints, Open Complaints, Closed Complaints, and Critical Severity count."*
   - Highlight the **Category Distribution** breakdown and **Recent AI Analyzed Complaints** cards.
2. Toggle the Theme Switcher (Sun/Moon icon) in the header:
   - *"The interface supports both Dark Mode and Light Mode with Google Inter typography and glassmorphic enterprise styling."*

---

## 🕒 Minute 5–8: Complaint Upload & Live LangGraph Trigger

1. Click **Log New Complaint** or navigate to `/upload`.
2. Fill out the form:
   - **Title**: `Blister Card Seal Integrity Defect`
   - **Product Name**: `Amoxicillin 500mg Capsules`
   - **Batch Number**: `AMX-2026-B88`
   - **Description**: `Customer reported foil backing perforation along blister pockets leading to capsule discoloration.`
3. Click **Submit & Trigger AI Processing**.
4. Point out the execution transition:
   - *"Upon submission, FastAPI triggers our 15-node LangGraph workflow. OCR parses file text, vector embeddings are generated, duplicate detection is run, and specialized agents analyze root causes."*

---

## 🕒 Minute 8–11: Complaint Details & AI Explainability

1. Observe the newly created Complaint Details page (`/complaints/1`):
   - Highlight the **Risk Badge** (`High Risk`), **Status Chip** (`CAPA Required`), and **AI Confidence Score** (`94%`).
2. Click through the Tabs:
   - **Overview Tab**: Raw complaint text and complainant contact info.
   - **AI Analysis & Reasoning Tab**: Executive AI summary, risk justification, and potential duplicate match alert.
   - **Root Cause & CAPA Tab**: Ishikawa 6M root cause factors (Machine/Material/Method) alongside Corrective & Preventive Action items with owner roles.
   - **Investigation Checklist Tab**: Actionable QA site inspection questions.
   - **Timeline & History Tab**: LangGraph 15-step execution timeline with exact step timestamps.

---

## 🕒 Minute 11–13: In-Context "Ask AI Assistant"

1. Click the purple **Ask AI Assistant** button.
2. Select a suggested follow-up question, or type:
   - *"Why is this complaint High Risk?"*
3. Show the response:
   - *"The assistant draws directly from complaint context to explain patient safety and sterile barrier packaging impact."*

---

## 🕒 Minute 13–15: Quality Analytics & Exports

1. Navigate to **Analytics** (`/analytics`):
   - Show CAPA Completion Rate (87.5%), Average Resolution Days, Monthly Complaint Trends, and Top Flagged Products.
2. Click **Export CSV** or **PDF Report** on any complaint:
   - *"All records and audit trails can be exported for regulatory inspection."*
