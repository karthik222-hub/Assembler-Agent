from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from llm.llm_client import llm_client

class IntegrationSuggester(BaseAgent):
    def __init__(self):
        super().__init__("integration_suggester")
    
    def execute(self, prompt: str) -> Dict[str, Any]:
        integration_prompt = f"""For this AI agent idea: "{prompt}", suggest the best integrations.

Please provide 3-4 integration suggestions in this exact format:

Type: [API/Database/SaaS/Cloud]
Name: [Integration name]
Purpose: [What it does]

Type: [API/Database/SaaS/Cloud]
Name: [Integration name]
Purpose: [What it does]

Type: [API/Database/SaaS/Cloud]
Name: [Integration name]
Purpose: [What it does]"""
        
        response = llm_client._call(integration_prompt)
        
        if "no integrations needed" in response.lower():
            result = {
                'integrations': [],
                'message': 'No integrations needed.'
            }
        else:
            integrations = self._parse_integrations(response)
            result = {
                'integrations': integrations,
                'count': len(integrations)
            }
        
        self.write_to_blackboard("integrations", result)
        return result
    
    def _parse_integrations(self, response: str) -> List[Dict[str, str]]:
        if "no integrations needed" in response.lower():
            return []
        
        integrations = []
        lines = response.strip().split('\n')
        current_integration = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                # Empty line - if we have a complete integration, add it
                if current_integration and 'type' in current_integration and 'name' in current_integration:
                    integrations.append(current_integration)
                    current_integration = {}
                continue
                
            if line.startswith('Type:'):
                # Start of new integration
                if current_integration and 'type' in current_integration and 'name' in current_integration:
                    integrations.append(current_integration)
                current_integration = {'type': line.split(':', 1)[1].strip()}
            elif line.startswith('Name:'):
                current_integration['name'] = line.split(':', 1)[1].strip()
            elif line.startswith('Purpose:'):
                current_integration['purpose'] = line.split(':', 1)[1].strip()
        
        # Don't forget the last integration
        if current_integration and 'type' in current_integration and 'name' in current_integration:
            integrations.append(current_integration)
        
        # If parsing failed, try to extract some basic integrations from the text
        if not integrations:
            integrations = self._fallback_parse_integrations(response)
        
        return integrations[:4]  # Limit to 4 integrations
    
    def _fallback_parse_integrations(self, response: str) -> List[Dict[str, str]]:
        """Fallback parsing for when the LLM doesn't follow the exact format"""
        integrations = []
        
        # Common integration patterns for math problems
        if 'math' in response.lower() or 'calculation' in response.lower():
            integrations.extend([
                {'type': 'API', 'name': 'Wolfram Alpha API', 'purpose': 'Advanced mathematical computations and problem solving'},
                {'type': 'Database', 'name': 'PostgreSQL', 'purpose': 'Store user progress and problem history'},
                {'type': 'API', 'name': 'Khan Academy API', 'purpose': 'Educational content and practice problems'}
            ])
        else:
            # Generic integrations
            integrations.extend([
                {'type': 'Database', 'name': 'PostgreSQL', 'purpose': 'Data storage and management'},
                {'type': 'API', 'name': 'OpenAI API', 'purpose': 'Natural language processing capabilities'},
                {'type': 'Cloud', 'name': 'AWS Services', 'purpose': 'Scalable cloud infrastructure'}
            ])
        
        return integrations