
import asyncio
import sys
import os

sys.path.append(os.getcwd())

from app.core.config import settings
from app.services.llm_service import llm_service

async def test():
    print("Testing LLM Service...")
    key = settings.OPENAI_API_KEY
    print(f"DEBUG: Key prefix: {key[:5] if key else 'None'}")
    print(f"DEBUG: Provider: {llm_service.provider}")
    
    try:
        response = await llm_service.get_chat_response([{"role": "user", "content": "Hello"}])
        print(f"Response: {response}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test())
