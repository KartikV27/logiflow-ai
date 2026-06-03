from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from app.models.chat import MessageRole
from bson import ObjectId

class MessageRequest(BaseModel):
    conversation_id: Optional[str] = None
    content: str

class MessageResponse(BaseModel):
    message_id: str
    conversation_id: str
    role: MessageRole
    content: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)

class UnreadMessages(BaseModel):
    session_id: str
    count: int

class ConversationSummary(BaseModel):
    conversation_id: str
    title: str
    last_message_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
