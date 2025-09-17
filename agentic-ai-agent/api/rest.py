from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from typing import Dict, Any, List, Optional, Union
from orchestrator.workflow import AgentWorkflow
from utils.config_loader import ConfigLoader
from api.chat import router as chat_router, register_agent
import uvicorn

app = FastAPI(title="Agentic AI Agent Builder", version="1.0.0")
app.include_router(chat_router)

class PromptRequest(BaseModel):
    prompt: str

class AssembleRequest(BaseModel):
    agent_name: str
    selected_idea: str
    selected_integrations: List[Dict[str, Any]]
    selected_output: Union[str, Dict[str, Any]]
    
    @field_validator('selected_output')
    @classmethod
    def validate_selected_output(cls, v):
        if isinstance(v, str):
            return {'format': 'Text', 'description': v}
        return v

class ExportRequest(BaseModel):
    agent_id: int
    format: str = "yaml"

workflow = AgentWorkflow()

@app.post("/generate")
async def generate_ideas(request: PromptRequest) -> Dict[str, Any]:
    """Generate ideas, integrations, and outputs for a prompt"""
    try:
        result = workflow.execute(request.prompt)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/assemble")
async def assemble_agent(request: AssembleRequest) -> Dict[str, Any]:
    """Assemble final agent from selected components"""
    try:
        config = {
            'agent_name': request.agent_name,
            'selected_idea': request.selected_idea,
            'selected_integrations': request.selected_integrations,
            'selected_output': request.selected_output
        }
        result = workflow.assemble_agent(config)
        
        # Save to database
        agent_id = workflow.save_agent({
            'name': request.agent_name,
            'prompt': request.selected_idea
        })
        
        # Register agent for chat
        register_agent(
            agent_id=agent_id,
            agent_name=request.agent_name,
            idea=request.selected_idea,
            integrations=request.selected_integrations,
            output_format=request.selected_output
        )
        
        result['agent_id'] = agent_id
        result['chat_endpoint'] = f'/chat (POST with agent_id: {agent_id})'
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/export/{agent_id}")
async def export_config(agent_id: int, format: str = "yaml") -> Dict[str, Any]:
    """Export agent configuration for CI/CD"""
    try:
        # Get agent data from database
        agent_data = workflow.agent_repo.get_agent(agent_id)
        if not agent_data:
            raise HTTPException(status_code=404, detail="Agent not found")
        
        config_str = ConfigLoader.export_agent_config(agent_data, format)
        return {
            'agent_id': agent_id,
            'format': format,
            'config': config_str
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)