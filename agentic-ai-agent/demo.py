#!/usr/bin/env python3
"""
Demo script for the Agentic AI Agent Builder
Shows the complete workflow from prompt to deployed agent
"""

from orchestrator.workflow import AgentWorkflow
from utils.config_loader import ConfigLoader
from orchestrator.deployment import DeploymentManager
import json

def main():
    print("🤖 Agentic AI Agent Builder Demo")
    print("=" * 50)
    
    # Initialize workflow
    workflow = AgentWorkflow()
    deployment_manager = DeploymentManager()
    
    # Step 1: Generate ideas, integrations, and outputs
    prompt = "Build a chatbot for customer support that can handle common inquiries and escalate complex issues"
    print(f"\n📝 Input Prompt: {prompt}")
    
    print("\n🔄 Generating ideas, integrations, and outputs...")
    result = workflow.execute(prompt)
    
    print(f"\n✅ Generation completed in {result['execution_time_ms']:.0f}ms")
    
    # Display results
    print("\n🎯 Generated Ideas:")
    for i, idea in enumerate(result['ideas'], 1):
        print(f"  {i}. {idea}")
    
    print("\n🔌 Suggested Integrations:")
    if result['integrations']:
        for integration in result['integrations']:
            print(f"  • {integration['name']} ({integration['type']}) - {integration.get('purpose', '')}")
    else:
        print("  • No integrations needed")
    
    print("\n📤 Output Options:")
    for i, output in enumerate(result['outputs'], 1):
        print(f"  {i}. {output['format']} - {output['description']}")
    
    # Step 2: Simulate user selection and assemble agent
    print("\n🔧 Assembling agent with selected components...")
    
    config = {
        'agent_name': 'CustomerSupportBot',
        'selected_idea': result['ideas'][0],  # Select first idea
        'selected_integrations': result['integrations'][:2] if result['integrations'] else [],  # Select first 2 integrations
        'selected_output': result['outputs'][0]  # Select first output
    }
    
    assembled_result = workflow.assemble_agent(config)
    
    print(f"\n✅ Agent '{assembled_result['agent_name']}' assembled successfully!")
    
    # Step 3: Generate deployment package
    print("\n📦 Generating deployment package...")
    
    validation = deployment_manager.validate_deployment(config, 'production')
    if validation['valid']:
        deployment_files = deployment_manager.create_deployment_package(config)
        print("✅ Deployment package created with files:")
        for filename in deployment_files.keys():
            print(f"  • {filename}")
    else:
        print("❌ Deployment validation failed:")
        for error in validation['errors']:
            print(f"  • {error}")
    
    # Step 4: Export configuration
    print("\n💾 Exporting configuration...")
    
    export_config = {
        'name': config['agent_name'],
        'prompt': prompt,
        'selected_idea': config['selected_idea'],
        'integrations': config['selected_integrations'],
        'output_format': config['selected_output']
    }
    
    yaml_config = ConfigLoader.export_agent_config(export_config, 'yaml')
    print("✅ YAML configuration generated")
    
    print("\n🎉 Demo completed! Your agent is ready for deployment.")
    print("\nNext steps:")
    print("1. Configure environment variables")
    print("2. Set up integrations")
    print("3. Deploy using Docker Compose")
    print("4. Monitor performance metrics")

if __name__ == "__main__":
    main()