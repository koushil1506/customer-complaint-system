from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import get_db
from app.core.dependencies import get_current_user
from app.repositories.complaint_repository import ComplaintRepository

router = APIRouter(prefix="", tags=["Dashboard & Analytics"])

@router.get("/dashboard")
async def get_dashboard_metrics(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    metrics = await comp_repo.get_dashboard_metrics()
    
    # Recent complaints
    recent_items, _ = await comp_repo.get_filtered(skip=0, limit=5)
    
    metrics["recent_complaints"] = [
        {
            "id": c.id,
            "tracking_number": c.tracking_number,
            "product_name": c.product_name,
            "status": str(c.status),
            "severity": str(c.severity),
            "risk_level": str(c.risk_level),
            "created_at": c.created_at
        }
        for c in recent_items
    ]
    return metrics

@router.get("/analytics")
async def get_analytics_data(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    comp_repo = ComplaintRepository(db)
    metrics = await comp_repo.get_dashboard_metrics()
    
    # Mock trends and distribution
    trends = [
        {"month": "Jan", "complaints": 12, "high_risk": 2},
        {"month": "Feb", "complaints": 19, "high_risk": 4},
        {"month": "Mar", "complaints": 15, "high_risk": 1},
        {"month": "Apr", "complaints": 24, "high_risk": 6},
        {"month": "May", "complaints": 28, "high_risk": 5},
        {"month": "Jun", "complaints": 32, "high_risk": 7},
    ]
    
    top_products = [
        {"product": "Amoxicillin 500mg Capsules", "count": 14},
        {"product": "Paracetamol 650mg Tablets", "count": 11},
        {"product": "Lipitor 20mg Film-coated", "count": 8},
        {"product": "Insulin Glargine Pen 100IU", "count": 5},
    ]

    return {
        "summary": metrics,
        "monthly_trends": trends,
        "top_products": top_products,
        "capa_completion_rate": 87.5,
        "avg_resolution_days": 4.2,
        "duplicate_rate_percentage": 6.8
    }
