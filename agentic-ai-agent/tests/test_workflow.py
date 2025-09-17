import pytest
from orchestrator.workflow import AgentWorkflow

class TestAgentWorkflow:
    def setup_method(self):
        self.workflow = AgentWorkflow()
    
    def test_execute_workflow(self):
        """Test complete workflow execution"""
        prompt = "Build a chatbot for customer support"
        result = self.workflow.execute(prompt)
        
        assert result['prompt'] == prompt
        assert 'ideas' in result
        assert len(result['ideas']) == 4
        assert 'integrations' in result
        assert 'outputs' in result
        assert len(result['outputs']) == 4
        assert 'execution_time_ms' in result
        assert result['status'] == 'completed'
    
    def test_assemble_agent(self):
        """Test agent assembly"""
        config = {
            'agent_name': 'test_agent',
            'selected_idea': 'Test idea',
            'selected_integrations': [],
            'selected_output': {'format': 'JSON', 'description': 'Test output'}
        }
        
        result = self.workflow.assemble_agent(config)
        
        assert result['agent_name'] == 'test_agent'
        assert 'agent_code' in result
        assert 'deployment_config' in result
        assert 'selected_components' in result

if __name__ == "__main__":
    pytest.main([__file__])