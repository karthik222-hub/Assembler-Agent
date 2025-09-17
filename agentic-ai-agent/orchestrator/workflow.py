from typing import Dict, Any
from agents.idea_generator import IdeaGenerator
from agents.integration_suggester import IntegrationSuggester
from agents.output_designer import OutputDesigner
from agents.system_assembler import SystemAssembler
# from database.repositories.agent_repo import AgentRepository
import time

class AgentWorkflow:
    def __init__(self):
        self.idea_generator = IdeaGenerator()
        self.integration_suggester = IntegrationSuggester()
        self.output_designer = OutputDesigner()
        self.system_assembler = SystemAssembler()
        # self.agent_repo = AgentRepository()
    
    def execute(self, prompt: str) -> Dict[str, Any]:
        """Execute the complete workflow for agent creation"""
        start_time = time.time()
        
        # Step 1: Generate ideas
        ideas_result = self.idea_generator.execute(prompt)
        
        # Step 2: Suggest integrations
        integrations_result = self.integration_suggester.execute(prompt)
        
        # Step 3: Design outputs
        outputs_result = self.output_designer.execute(prompt)
        
        execution_time = (time.time() - start_time) * 1000  # Convert to ms
        
        result = {
            'prompt': prompt,
            'ideas': ideas_result['ideas'],
            'integrations': integrations_result.get('integrations', []),
            'outputs': outputs_result['outputs'],
            'execution_time_ms': execution_time,
            'status': 'completed'
        }
        
        return result
    
    def assemble_agent(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Assemble final agent with selected components"""
        result = self.system_assembler.execute(config)
        
        # Add agent ID
        agent_id = self.save_agent({
            'name': config.get('agent_name', 'unnamed_agent'),
            'prompt': config.get('selected_idea', '')
        })
        result['agent_id'] = agent_id
        
        return result
    
    def save_agent(self, agent_data: Dict[str, Any]) -> int:
        """Save agent to database"""
        # return self.agent_repo.create_agent(agent_data)
        return 1  # Mock agent ID for demo