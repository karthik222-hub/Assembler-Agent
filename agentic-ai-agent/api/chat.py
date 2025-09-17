from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from llm.llm_client import llm_client

router = APIRouter()

class ChatRequest(BaseModel):
    agent_id: int
    message: str

class ConversationalAgent:
    def __init__(self, agent_name: str, idea: str, integrations: list, output_format: dict):
        self.name = agent_name
        self.idea = idea
        self.integrations = integrations
        self.output_format = output_format
        self.context = f"You are {agent_name}, {idea}. You use {', '.join([i.get('name', '') for i in integrations])} integrations and respond in {output_format.get('format', 'text')} format."
    
    def chat(self, message: str) -> str:
        chat_prompt = f"You are {self.name}, {self.idea}. Respond naturally to: {message}"
        return llm_client._call(chat_prompt)

# Store active agents
active_agents: Dict[int, ConversationalAgent] = {}

@router.post("/chat")
async def chat_with_agent(request: ChatRequest) -> Dict[str, Any]:
    if request.agent_id not in active_agents:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    agent = active_agents[request.agent_id]
    response = agent.chat(request.message)
    
    return {
        "agent_name": agent.name,
        "response": response,
        "format": agent.output_format.get('format', 'text')
    }

def register_agent(agent_id: int, agent_name: str, idea: str, integrations: list, output_format: dict):
    active_agents[agent_id] = ConversationalAgent(agent_name, idea, integrations, output_format)