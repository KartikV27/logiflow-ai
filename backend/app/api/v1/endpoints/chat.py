from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.api.v1.deps import get_current_user
from app.models.user import User
from app.schemas.chat import MessageRequest, MessageResponse, ConversationSummary
from app.services.chat_service import chat_service

router = APIRouter()

@router.get("/ping")
async def ping():
    return {"status": "ok"}


@router.post("/message", response_model=MessageResponse)
async def send_message(
    request: MessageRequest,
    current_user: User = Depends(get_current_user)
):
    return await chat_service.process_message(current_user, request)

@router.get("/conversations", response_model=List[ConversationSummary])
async def get_conversations(
    current_user: User = Depends(get_current_user)
):
    return await chat_service.get_user_conversations(str(current_user.id))

@router.get("/conversations/{conversation_id}", response_model=List[MessageResponse])
async def get_conversation_messages(
    conversation_id: str,
    current_user: User = Depends(get_current_user)
):
    return await chat_service.get_messages(conversation_id, str(current_user.id))
