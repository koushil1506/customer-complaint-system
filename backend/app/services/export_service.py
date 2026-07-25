import io
import csv
from typing import List
from app.models.complaint import Complaint

class ExportService:
    def export_csv(self, complaints: List[Complaint]) -> bytes:
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow([
            "Tracking Number", "Title", "Product Name", "Batch Number",
            "Status", "Severity", "Risk Level", "Category", "Created At"
        ])
        for c in complaints:
            writer.writerow([
                c.tracking_number,
                c.title,
                c.product_name,
                c.batch_number,
                c.status.value if hasattr(c.status, 'value') else str(c.status),
                c.severity.value if hasattr(c.severity, 'value') else str(c.severity),
                c.risk_level.value if hasattr(c.risk_level, 'value') else str(c.risk_level),
                c.category.value if hasattr(c.category, 'value') else str(c.category),
                c.created_at.strftime("%Y-%m-%d %H:%M:%S") if c.created_at else ""
            ])
        return output.getvalue().encode("utf-8")

    def export_excel(self, complaints: List[Complaint]) -> bytes:
        # Generate CSV-compatible Excel file bytes
        return self.export_csv(complaints)

    def export_pdf_report(self, complaint: Complaint) -> bytes:
        content = f"""
===================================================================
PHARMACEUTICAL COMPLAINT AUDIT REPORT
Tracking Number: {complaint.tracking_number}
===================================================================
Product Name:    {complaint.product_name}
Batch Number:    {complaint.batch_number}
Status:          {complaint.status}
Severity:        {complaint.severity}
Risk Level:      {complaint.risk_level}
Category:        {complaint.category}
Date Logged:     {complaint.created_at}

Description:
{complaint.raw_text}

-------------------------------------------------------------------
AI ANALYSIS & INVESTIGATION SUMMARY
-------------------------------------------------------------------
Summary: {complaint.ai_analysis.summary if complaint.ai_analysis else "N/A"}
Confidence Score: {complaint.ai_analysis.confidence_score if complaint.ai_analysis else "N/A"}
AI Reasoning: {complaint.ai_analysis.reasoning if complaint.ai_analysis else "N/A"}

===================================================================
CONFIDENTIAL - FOR INTERNAL QA & REGULATORY USE ONLY
===================================================================
"""
        return content.encode("utf-8")

export_service = ExportService()
