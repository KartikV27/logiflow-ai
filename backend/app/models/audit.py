from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Any
from datetime import datetime
from enum import Enum
from bson import ObjectId
from app.models.user import PyObjectId

class AuditAction(str, Enum):
    LOGIN = "LOGIN"
    CHAT_QUERY = "CHAT_QUERY"
    VIEW_DOCUMENT = "VIEW_DOCUMENT"
    EXPORT_DATA = "EXPORT_DATA"

class AuditLog(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    user_id: PyObjectId
    action: AuditAction
    resource_id: Optional[str] = None
    ip_address: Optional[str] = None
    details: Optional[dict] = None

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str}
    )
