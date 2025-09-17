from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from utils.code_generator import CodeGenerator

class SystemAssembler(BaseAgent):
    def __init__(self):
        super().__init__("system_assembler")
        self.code_generator = CodeGenerator()
    
    def execute(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Assemble final agent from selected components"""
        
        selected_idea = config.get('selected_idea')
        selected_integrations = config.get('selected_integrations', [])
        selected_output = config.get('selected_output')
        agent_name = config.get('agent_name', 'custom_agent')
        
        # Generate contextual response based on components
        response = self._generate_agent_response(
            name=agent_name,
            idea=selected_idea,
            integrations=selected_integrations,
            output_format=selected_output
        )
        
        # Generate deployment config
        deployment_config = self.code_generator.generate_deployment_config(
            agent_name=agent_name,
            integrations=selected_integrations
        )
        
        result = {
            'agent_name': agent_name,
            'response': response,
            'deployment_config': deployment_config,
            'selected_components': {
                'idea': selected_idea,
                'integrations': selected_integrations,
                'output': selected_output
            }
        }
        
        self.write_to_blackboard("assembled_agent", result)
        return result
    
    def _generate_agent_response(self, name: str, idea: str, integrations: List[Dict], output_format: Dict) -> str:
        """Generate agent response based on selected components"""
        
        # Extract output format details
        if isinstance(output_format, dict):
            format_type = output_format.get('format', 'Text')
            format_desc = output_format.get('description', '')
        else:
            format_type = 'Text'
            format_desc = str(output_format)
        
        # Generate contextual response
        integration_names = [i.get('name', '') for i in integrations] if integrations else ['None']
        
        response = f"""Agent '{name}' has been successfully created!

Core Functionality: {idea}

Integrated Services: {', '.join(integration_names)}

Output Format: {format_type} - {format_desc}

Your agent is now ready to handle requests and will provide responses in the specified format using the configured integrations. The agent combines the selected idea with the chosen integrations to deliver optimal results."""
        
        return response