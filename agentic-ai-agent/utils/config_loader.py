import yaml
import json
from typing import Dict, Any, Union
from pathlib import Path

class ConfigLoader:
    @staticmethod
    def load_yaml(file_path: Union[str, Path]) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        with open(file_path, 'r') as file:
            return yaml.safe_load(file)
    
    @staticmethod
    def load_json(file_path: Union[str, Path]) -> Dict[str, Any]:
        """Load configuration from JSON file"""
        with open(file_path, 'r') as file:
            return json.load(file)
    
    @staticmethod
    def save_yaml(data: Dict[str, Any], file_path: Union[str, Path]):
        """Save configuration to YAML file"""
        with open(file_path, 'w') as file:
            yaml.dump(data, file, default_flow_style=False, indent=2)
    
    @staticmethod
    def save_json(data: Dict[str, Any], file_path: Union[str, Path]):
        """Save configuration to JSON file"""
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=2)
    
    @staticmethod
    def export_agent_config(agent_data: Dict[str, Any], format: str = 'yaml') -> str:
        """Export agent configuration for CI/CD"""
        config = {
            'agent': {
                'name': agent_data.get('name'),
                'version': agent_data.get('version', '1.0.0'),
                'description': agent_data.get('prompt')
            },
            'components': {
                'selected_idea': agent_data.get('selected_idea'),
                'integrations': agent_data.get('integrations', []),
                'output_format': agent_data.get('output_format')
            },
            'deployment': agent_data.get('deployment_config', {})
        }
        
        if format.lower() == 'yaml':
            return yaml.dump(config, default_flow_style=False, indent=2)
        else:
            return json.dumps(config, indent=2)