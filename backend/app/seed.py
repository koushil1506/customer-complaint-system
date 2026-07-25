import asyncio
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config.database import AsyncSessionLocal, Base, engine
from app.core.config.security import get_password_hash
from app.models.user import User, UserRole
from app.models.complaint import Complaint, ComplaintStatus, ComplaintSeverity, RiskLevel, ComplaintCategory
from app.models.analysis import ComplaintAIAnalysis
from app.models.notification import Notification

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def seed_data():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        # 1. Create Default Users if not existing
        admin_user = User(
            email="admin@pharma.com",
            hashed_password=get_password_hash("Admin@123"),
            full_name="Dr. Eleanor Vance (Admin)",
            role=UserRole.ADMIN,
            department="Global Quality Assurance"
        )
        qa_manager = User(
            email="qa@pharma.com",
            hashed_password=get_password_hash("QaManager@123"),
            full_name="Marcus Brody (QA Manager)",
            role=UserRole.QA_MANAGER,
            department="Site Quality Compliance"
        )
        operator_user = User(
            email="operator@pharma.com",
            hashed_password=get_password_hash("Operator@123"),
            full_name="Sarah Jenkins (Operator)",
            role=UserRole.OPERATOR,
            department="Packaging & Inspection"
        )
        
        db.add_all([admin_user, qa_manager, operator_user])
        await db.commit()
        await db.refresh(admin_user)
        await db.refresh(qa_manager)
        await db.refresh(operator_user)
        logger.info("Users seeded successfully.")

        # 2. Seed Sample Complaints
        comp1 = Complaint(
            tracking_number="CMP-2026-1001",
            title="Blister Foil Perforation Defect & Seal Integrity Leak",
            product_name="Amoxicillin 500mg Capsules",
            batch_number="AMX-2026-B88",
            reporter_type="Hospital Pharmacy Specialist",
            complainant_name="St. Jude Medical Center",
            complainant_contact="qa@stjude.org",
            status=ComplaintStatus.CAPA_REQUIRED,
            severity=ComplaintSeverity.CRITICAL,
            risk_level=RiskLevel.HIGH,
            category=ComplaintCategory.PACKAGING,
            raw_text="Customer reported that multiple blister cards from batch AMX-2026-B88 exhibited micro-perforations along the aluminum foil backing, leading to moisture degradation and discoloration of capsules.",
            created_by_id=qa_manager.id,
            assigned_to_id=qa_manager.id
        )

        comp2 = Complaint(
            tracking_number="CMP-2026-1002",
            title="Extraneous Black Particulate Contamination in Vials",
            product_name="Insulin Glargine Pen 100IU",
            batch_number="INS-2026-C42",
            reporter_type="Clinic Patient",
            complainant_name="Robert Taylor",
            complainant_contact="rtaylor@email.com",
            status=ComplaintStatus.UNDER_INVESTIGATION,
            severity=ComplaintSeverity.CRITICAL,
            risk_level=RiskLevel.HIGH,
            category=ComplaintCategory.CONTAMINATION,
            raw_text="Patient observed visible dark particulate floating inside the cartridge liquid of Insulin Glargine Pen prior to administration.",
            created_by_id=operator_user.id,
            assigned_to_id=qa_manager.id
        )

        comp3 = Complaint(
            tracking_number="CMP-2026-1003",
            title="Illegible Lot Number Expiry Date Printing on Outer Carton",
            product_name="Paracetamol 650mg Tablets",
            batch_number="PCT-2026-A12",
            reporter_type="Retail Distributor",
            complainant_name="Walgreens QA Unit",
            complainant_contact="dist@walgreens.com",
            status=ComplaintStatus.CLOSED,
            severity=ComplaintSeverity.MINOR,
            risk_level=RiskLevel.LOW,
            category=ComplaintCategory.LABELLING,
            raw_text="Inkjet printer smudging on batch PCT-2026-A12 rendered the expiration date difficult to read for retail shelf inspection.",
            created_by_id=operator_user.id,
            assigned_to_id=operator_user.id
        )

        db.add_all([comp1, comp2, comp3])
        await db.commit()
        await db.refresh(comp1)
        await db.refresh(comp2)
        await db.refresh(comp3)
        logger.info("Sample complaints seeded successfully.")

        # 3. Seed AI Analyses
        ai1 = ComplaintAIAnalysis(
            complaint_id=comp1.id,
            summary="Perforation defect on aluminum blister backing causing moisture ingress in Amoxicillin 500mg (Batch AMX-2026-B88).",
            confidence_score=0.94,
            detected_category="Packaging",
            predicted_severity="Critical",
            predicted_risk="High",
            is_duplicate=False,
            root_causes=[
                {"factor": "Machine", "cause": "Overheated knurling roller temperature on Packaging Line 3.", "probability": "High"},
                {"factor": "Material", "cause": "Foil thickness tolerance below 20 microns in vendor Lot F-402.", "probability": "Medium"}
            ],
            capa_recommendations=[
                {"type": "Corrective Action", "action": "Quarantine batch AMX-2026-B88 retain samples and perform 100% dye ingress leak testing.", "owner_role": "QA Inspection Manager", "target_days": 3},
                {"type": "Preventive Action", "action": "Recalibrate sealing temperature sensors and install optical vision automated inspection system.", "owner_role": "Packaging Engineering", "target_days": 14}
            ],
            investigation_questions=[
                "Were sealing temperature sensor calibration logs verified prior to line startup?",
                "Did line clearance records show any foil roll splicing issues during the batch run?",
                "What were the in-process seal integrity leak test results on batch record page 12?"
            ],
            completeness_score=0.92,
            suggested_next_actions=["Issue stock hold", "Perform dye ingress test", "Notify QA Director"],
            ai_explanation="Classified as High Risk due to potential product degradation and breach of sterile barrier packaging compliance.",
            reasoning="Classified as High Risk due to potential product degradation and breach of sterile barrier packaging compliance.",
            model_used="gemma2-9b-it",
            processing_timeline={"ocr": "2026-07-24T10:00:00Z", "summarization": "2026-07-24T10:00:02Z", "capa": "2026-07-24T10:00:05Z"}
        )

        db.add(ai1)
        
        # Seed initial notification
        notif = Notification(
            user_id=qa_manager.id,
            title="Critical Complaint Logged",
            message="Critical complaint CMP-2026-1001 requires immediate QA review.",
            type="alert",
            link="/complaints/1"
        )
        db.add(notif)
        
        await db.commit()
        logger.info("Database seeding completed cleanly!")

if __name__ == "__main__":
    asyncio.run(seed_data())
