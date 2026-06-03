from app.core.database import db
from app.models.chat import ChatSession, ChatMessage, MessageRole
from app.schemas.chat import MessageRequest, MessageResponse, ConversationSummary
from app.services.llm_service import llm_service
from app.models.user import User
from bson import ObjectId
from datetime import datetime
from typing import List

class ChatService:
    async def get_user_conversations(self, user_id: str) -> List[ConversationSummary]:
        cursor = db.get_db().chat_sessions.find({"user_id": ObjectId(user_id)}).sort("updated_at", -1)
        conversations = []
        async for doc in cursor:
            conversations.append(ConversationSummary(
                conversation_id=str(doc["_id"]),
                title=doc["title"],
                last_message_at=doc["updated_at"]
            ))
        return conversations

    async def get_messages(self, conversation_id: str, user_id: str) -> List[MessageResponse]:
        # Validate ownership
        session = await db.get_db().chat_sessions.find_one({"_id": ObjectId(conversation_id), "user_id": ObjectId(user_id)})
        if not session:
            return [] # or raise 404
            
        cursor = db.get_db().chat_messages.find({"session_id": ObjectId(conversation_id)}).sort("timestamp", 1)
        messages = []
        async for doc in cursor:
            messages.append(MessageResponse(
                message_id=str(doc["_id"]),
                conversation_id=conversation_id,
                role=doc["role"],
                content=doc["content"],
                timestamp=doc["timestamp"]
            ))
        return messages

    async def process_message(self, user: User, request: MessageRequest) -> MessageResponse:
        db_client = db.get_db()
        
        # 1. Get or Create Session
        if request.conversation_id:
            session = await db_client.chat_sessions.find_one({"_id": ObjectId(request.conversation_id), "user_id": user.id})
            if not session:
                # Fallback: create new if not found (or raise error)
                session_id = await self._create_session(user.id, request.content[:30])
            else:
                session_id = session["_id"]
        else:
             session_id = await self._create_session(user.id, request.content[:30])
        
        # Audit Log
        from app.services.audit_service import audit_service
        from app.models.audit import AuditAction
        await audit_service.log_event(
            user_id=user.id,
            action=AuditAction.CHAT_QUERY,
            resource_id=str(session_id),
            details={"content_length": len(request.content)}
        )

        # 2. Save User Message
        user_msg = ChatMessage(
            session_id=session_id,
            role=MessageRole.USER,
            content=request.content
        )
        await db_client.chat_messages.insert_one(user_msg.dict(by_alias=True))

        # 3. Retrieve Context (History)
        # For now, just last 5 messages
        history_cursor = db_client.chat_messages.find({"session_id": session_id}).sort("timestamp", 1).limit(10) # simplified
        history = []
        async for doc in history_cursor:
             history.append({"role": doc["role"], "content": doc["content"]})
        
        # 4. Call LLM with RAG
        # Retrieve Context from Knowledge Base
        from app.services.rag_service import rag_service
        context = rag_service.query(request.content)
        
        system_prompt = "You are a Logistics Assistant. Use the provided context to answer questions. If the answer is not in the context, use your general knowledge but mention that it's not from the domain data."
        
        ai_response_text = await llm_service.get_chat_response(history, system_prompt=system_prompt, context=context)

        # 5. Save AI Response
        ai_msg = ChatMessage(
            session_id=session_id,
            role=MessageRole.ASSISTANT,
            content=ai_response_text
        )
        result = await db_client.chat_messages.insert_one(ai_msg.dict(by_alias=True))
        
        # 6. Update Session
        await db_client.chat_sessions.update_one(
            {"_id": session_id},
            {"$set": {"updated_at": datetime.utcnow()}}
        )

        return MessageResponse(
            message_id=str(result.inserted_id),
            conversation_id=str(session_id),
            role=MessageRole.ASSISTANT,
            content=ai_response_text,
            timestamp=ai_msg.timestamp
        )

    async def _create_session(self, user_id: ObjectId, title_preview: str) -> ObjectId:
        new_session = ChatSession(
            user_id=user_id,
            title=title_preview or "New Conversation"
        )
        result = await db.get_db().chat_sessions.insert_one(new_session.dict(by_alias=True))
        return result.inserted_id

chat_service = ChatService()
