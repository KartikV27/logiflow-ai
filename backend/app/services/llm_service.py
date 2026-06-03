
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.tools import tool
from app.core.config import settings
from typing import List, Dict, Any

# Define Tools (Move to a separate file later if it grows)
@tool
def get_server_location():
    """Returns the physical location of the server."""
    return "The server is located in Mumbai, India."

class LLMService:
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        if not self.api_key:
            print("Warning: Gemini API Key not found.")

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=self.api_key,
            temperature=0.7
        )
        
        self.tools = [get_server_location]
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    async def get_chat_response(self, messages: List[Dict[str, str]], system_prompt: str = None, context: str = "") -> str:
        try:
            lc_messages = []
            
            # System Prompt with Context
            full_system_prompt = system_prompt or "You are a helpful AI assistant."
            if context:
                full_system_prompt += f"\n\nContext from Knowledge Base:\n{context}\n\nUse this context to answer the user's question if relevant."
            
            lc_messages.append(SystemMessage(content=full_system_prompt))

            # History
            for msg in messages:
                if msg["role"] == "user":
                    lc_messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    lc_messages.append(AIMessage(content=msg["content"]))
                # Handle function messages later if needed

            # Invoke
            response = await self.llm_with_tools.ainvoke(lc_messages)
            
            # Check for tool calls
            if response.tool_calls:
                # For simplicity in this iteration, we just execute the first tool and return its result 
                # In a full agent loop, we'd feed this back. 
                # Here we will just append the tool result to the response text.
                tool_call = response.tool_calls[0]
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                
                if tool_name == "get_server_location":
                   tool_result = get_server_location.invoke(tool_args)
                   return f"Tool execution ({tool_name}): {tool_result}"
                
                return f"I wanted to call tool {tool_name} but it's not fully implemented safely yet."

            return response.content

        except Exception as e:
            print(f"LLM Error: {e}")
            return f"I apologize, but I am currently unable to process your request. Error: {str(e)}"

llm_service = LLMService()
