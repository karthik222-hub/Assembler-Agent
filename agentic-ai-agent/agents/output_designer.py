from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from llm.llm_client import llm_client

class OutputDesigner(BaseAgent):
    def __init__(self):
        super().__init__("output_designer")
    
    def execute(self, prompt: str) -> Dict[str, Any]:
        output_prompt = f"""For this AI agent: "{prompt}"

Design exactly 4 different output options that match the user's needs.

Please provide exactly 4 outputs in this format:

1. Format: [Output type] - Description: [What it provides]
2. Format: [Output type] - Description: [What it provides]  
3. Format: [Output type] - Description: [What it provides]
4. Format: [Output type] - Description: [What it provides]

Consider these output types:
- Text responses (structured, conversational, reports)
- Data formats (JSON, CSV, XML)
- Visual outputs (charts, dashboards, images)
- Actions (API calls, file operations, notifications)"""
        
        response = llm_client._call(output_prompt)
        outputs = self._parse_outputs(response)
        
        result = {
            'outputs': outputs,
            'count': len(outputs)
        }
        
        self.write_to_blackboard("outputs", result)
        return result
    
    def _parse_outputs(self, response: str) -> List[Dict[str, str]]:
        outputs = []
        lines = response.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if line and any(line.startswith(f"{i}.") for i in range(1, 5)):
                if 'Format:' in line and 'Description:' in line:
                    try:
                        # Remove the number prefix
                        content = line.split('.', 1)[1].strip()
                        parts = content.split('Format:', 1)[1].split('Description:', 1)
                        if len(parts) == 2:
                            format_type = parts[0].strip(' -')
                            description = parts[1].strip(' -')
                            outputs.append({
                                'format': format_type,
                                'description': description
                            })
                    except:
                        continue
        
        # If parsing failed, provide fallback outputs
        if not outputs:
            outputs = self._fallback_parse_outputs(response)
        
        return outputs[:4]
    
    def _fallback_parse_outputs(self, response: str) -> List[Dict[str, str]]:
        """Fallback parsing for when the LLM doesn't follow the exact format"""
        outputs = []
        
        # Check if it's math-related
        if 'math' in response.lower() or 'calculation' in response.lower():
            outputs = [
                {'format': 'Step-by-step Solution', 'description': 'Detailed mathematical solution with explanations'},
                {'format': 'Interactive Calculator', 'description': 'Web-based calculator interface for problem solving'},
                {'format': 'Progress Report', 'description': 'PDF report showing learning progress and areas for improvement'},
                {'format': 'Practice Problems', 'description': 'Generated practice problems based on difficulty level'}
            ]
        else:
            # Generic outputs
            outputs = [
                {'format': 'Text Response', 'description': 'Natural language conversational replies'},
                {'format': 'JSON Data', 'description': 'Structured data output for API integration'},
                {'format': 'Web Dashboard', 'description': 'Interactive web interface with real-time updates'},
                {'format': 'Email Reports', 'description': 'Automated email summaries and notifications'}
            ]
        
        return outputs