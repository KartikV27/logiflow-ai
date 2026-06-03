from app.core.database import db
from app.models.audit import AuditLog, AuditAction
from app.models.user import User
from bson import ObjectId
from typing import Optional, Dict

class AuditService:
    async def log_event(
        self,
        user_id: ObjectId,
        action: AuditAction,
        resource_id: Optional[str] = None,
        ip_address: Optional[str] = None,
        details: Optional[Dict] = None
    ):
        try:
            log_entry = AuditLog(
                user_id=user_id,
                action=action,
                resource_id=resource_id,
                ip_address=ip_address,
                details=details
            )
            await db.get_db().audit_logs.insert_one(log_entry.dict(by_alias=True))
        except Exception as e:
            # Fallback logging to stdout if DB fails, to ensure trail exists
            print(f"FAILED TO WRITE AUDIT LOG: {e} - Data: {action} by {user_id}")

audit_service = AuditService()
