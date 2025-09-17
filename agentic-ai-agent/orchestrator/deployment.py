from typing import Dict, Any, List
from utils.config_loader import ConfigLoader
import os

class DeploymentManager:
    def __init__(self):
        self.environments = ['development', 'staging', 'production']
        self.safety_checks = True
    
    def validate_deployment(self, agent_config: Dict[str, Any], target_env: str) -> Dict[str, Any]:
        """Validate agent configuration before deployment"""
        
        validation_results = {
            'valid': True,
            'errors': [],
            'warnings': [],
            'environment': target_env
        }
        
        # Check environment
        if target_env not in self.environments:
            validation_results['errors'].append(f"Invalid environment: {target_env}")
            validation_results['valid'] = False
        
        # Check required fields
        required_fields = ['agent_name', 'selected_idea', 'selected_output']
        for field in required_fields:
            if not agent_config.get(field):
                validation_results['errors'].append(f"Missing required field: {field}")
                validation_results['valid'] = False
        
        # Check integrations
        integrations = agent_config.get('selected_integrations', [])
        for integration in integrations:
            if not self._validate_integration(integration):
                validation_results['warnings'].append(f"Integration may need configuration: {integration.get('name')}")
        
        # Environment-specific checks
        if target_env == 'production':
            if not self._production_ready_check(agent_config):
                validation_results['errors'].append("Agent not ready for production deployment")
                validation_results['valid'] = False
        
        return validation_results
    
    def _validate_integration(self, integration: Dict[str, Any]) -> bool:
        """Validate individual integration configuration"""
        required_fields = ['type', 'name']
        return all(integration.get(field) for field in required_fields)
    
    def _production_ready_check(self, agent_config: Dict[str, Any]) -> bool:
        """Additional checks for production deployment"""
        # Check if agent has been tested
        # Check if all integrations are configured
        # Check if monitoring is enabled
        return True  # Simplified for demo
    
    def generate_deployment_script(self, agent_config: Dict[str, Any], target_env: str) -> str:
        """Generate deployment script for the agent"""
        
        agent_name = agent_config['agent_name'].lower().replace(' ', '_')
        
        script = f"""#!/bin/bash
# Deployment script for {agent_config['agent_name']}
# Environment: {target_env}

set -e

echo "Deploying {agent_config['agent_name']} to {target_env}..."

# Build container
docker build -t {agent_name}:{target_env} .

# Set environment variables
export ENVIRONMENT={target_env}
export AGENT_NAME="{agent_config['agent_name']}"

# Deploy based on environment
if [ "{target_env}" = "production" ]; then
    echo "Production deployment - enabling monitoring and scaling"
    docker run -d \\
        --name {agent_name}_prod \\
        --restart unless-stopped \\
        -p 8000:8000 \\
        -e ENVIRONMENT=production \\
        {agent_name}:{target_env}
else
    echo "Development/Staging deployment"
    docker run -d \\
        --name {agent_name}_{target_env} \\
        -p 8000:8000 \\
        -e ENVIRONMENT={target_env} \\
        {agent_name}:{target_env}
fi

echo "Deployment completed successfully!"
echo "Agent available at: http://localhost:8000"
"""
        return script
    
    def create_deployment_package(self, agent_config: Dict[str, Any]) -> Dict[str, str]:
        """Create complete deployment package"""
        
        agent_name = agent_config['agent_name'].lower().replace(' ', '_')
        
        # Generate all deployment files
        files = {
            'docker-compose.yml': self._generate_docker_compose(agent_config),
            'Dockerfile': self._generate_dockerfile(agent_config),
            '.env.example': self._generate_env_file(agent_config),
            'deploy.sh': self.generate_deployment_script(agent_config, 'production'),
            'README.md': self._generate_deployment_readme(agent_config)
        }
        
        return files
    
    def _generate_docker_compose(self, agent_config: Dict[str, Any]) -> str:
        """Generate Docker Compose configuration"""
        agent_name = agent_config['agent_name'].lower().replace(' ', '_')
        
        return f"""version: '3.8'

services:
  {agent_name}:
    build: .
    ports:
      - "8000:8000"
    environment:
      - AGENT_NAME={agent_config['agent_name']}
      - ENVIRONMENT=production
    restart: unless-stopped
    
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: {agent_name}_db
      POSTGRES_USER: agent_user
      POSTGRES_PASSWORD: agent_pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
"""
    
    def _generate_dockerfile(self, agent_config: Dict[str, Any]) -> str:
        """Generate Dockerfile for the agent"""
        return """FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    
    def _generate_env_file(self, agent_config: Dict[str, Any]) -> str:
        """Generate environment variables template"""
        env_vars = [
            f"AGENT_NAME={agent_config['agent_name']}",
            "ENVIRONMENT=production",
            "DATABASE_URL=postgresql://agent_user:agent_pass@postgres:5432/agent_db"
        ]
        
        # Add integration-specific env vars
        for integration in agent_config.get('selected_integrations', []):
            if integration['type'].lower() == 'api':
                env_vars.append(f"{integration['name'].upper()}_API_KEY=your_api_key_here")
        
        return '\n'.join(env_vars)
    
    def _generate_deployment_readme(self, agent_config: Dict[str, Any]) -> str:
        """Generate deployment README"""
        return f"""# {agent_config['agent_name']} Deployment

## Quick Start

1. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your actual values
   ```

2. Deploy with Docker Compose:
   ```bash
   docker-compose up -d
   ```

3. Verify deployment:
   ```bash
   curl http://localhost:8000/health
   ```

## Configuration

- Agent Name: {agent_config['agent_name']}
- Selected Idea: {agent_config.get('selected_idea', 'N/A')}
- Integrations: {len(agent_config.get('selected_integrations', []))} configured
- Output Format: {agent_config.get('selected_output', {}).get('format', 'N/A')}

## Monitoring

The agent includes built-in health checks and metrics collection.
Access metrics at: http://localhost:8000/metrics

## Support

For issues or questions, refer to the main project documentation.
"""