from typing import Dict, Any, List
import yaml
import json

class CodeGenerator:
    def generate_agent_code(self, name: str, idea: str, integrations: List[Dict], output_format: Dict) -> str:
        """Generate deployable Python code for the agent"""
        
        imports = self._generate_imports(integrations)
        integration_code = self._generate_integration_code(integrations)
        output_code = self._generate_output_code(output_format)
        
        code = f'''"""
Generated Agent: {name}
Idea: {idea}
"""

{imports}

class {name.replace(' ', '').replace('-', '_').title()}Agent:
    def __init__(self):
        self.name = "{name}"
        self.description = "{idea}"
        {integration_code}
    
    def execute(self, input_data):
        """Main execution method"""
        try:
            # Process input
            processed_data = self._process_input(input_data)
            
            # Generate response
            result = self._generate_response(processed_data)
            
            # Format output
            return self._format_output(result)
            
        except Exception as e:
            return {{"error": str(e), "status": "failed"}}
    
    def _process_input(self, input_data):
        """Process and validate input data"""
        return input_data
    
    def _generate_response(self, data):
        """Generate the main response"""
        # Implementation based on the idea: {idea}
        return {{"message": "Response generated", "data": data}}
    
    {output_code}

if __name__ == "__main__":
    agent = {name.replace(' ', '').replace('-', '_').title()}Agent()
    result = agent.execute("test input")
    print(result)
'''
        return code
    
    def _generate_imports(self, integrations: List[Dict]) -> str:
        imports = ["import json", "from typing import Dict, Any"]
        
        for integration in integrations:
            if integration['type'].lower() == 'api':
                imports.append("import requests")
            elif integration['type'].lower() == 'database':
                imports.append("import psycopg2")
        
        return '\n'.join(imports)
    
    def _generate_integration_code(self, integrations: List[Dict]) -> str:
        if not integrations:
            return ""
        
        code_lines = []
        for integration in integrations:
            if integration['type'].lower() == 'api':
                code_lines.append(f"        self.{integration['name'].lower()}_client = requests.Session()")
            elif integration['type'].lower() == 'database':
                code_lines.append(f"        self.{integration['name'].lower()}_conn = None")
        
        return '\n'.join(code_lines)
    
    def _generate_output_code(self, output_format: Dict) -> str:
        format_type = output_format.get('format', 'json').lower()
        
        if 'json' in format_type:
            return '''    def _format_output(self, result):
        """Format output as JSON"""
        return json.dumps(result, indent=2)'''
        elif 'text' in format_type:
            return '''    def _format_output(self, result):
        """Format output as text"""
        return str(result.get('message', result))'''
        else:
            return '''    def _format_output(self, result):
        """Format output"""
        return result'''
    
    def generate_deployment_config(self, agent_name: str, integrations: List[Dict]) -> Dict[str, Any]:
        """Generate deployment configuration"""
        
        config = {
            'agent_name': agent_name,
            'version': '1.0.0',
            'runtime': 'python3.11',
            'dependencies': ['requests', 'psycopg2-binary'],
            'environment_variables': {},
            'integrations': integrations,
            'deployment': {
                'type': 'container',
                'port': 8000,
                'health_check': '/health'
            }
        }
        
        # Add integration-specific configs
        for integration in integrations:
            if integration['type'].lower() == 'database':
                config['environment_variables']['DATABASE_URL'] = 'postgresql://user:pass@localhost:5432/db'
            elif integration['type'].lower() == 'api':
                config['environment_variables'][f"{integration['name'].upper()}_API_KEY"] = 'your_api_key_here'
        
        return config