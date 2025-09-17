import typer
from typing import Optional
from orchestrator.workflow import AgentWorkflow
from utils.config_loader import ConfigLoader
import json

app = typer.Typer()
workflow = AgentWorkflow()

@app.command()
def generate(prompt: str):
    """Generate ideas, integrations, and outputs for a prompt"""
    typer.echo(f"Generating ideas for: {prompt}")
    
    result = workflow.execute(prompt)
    
    typer.echo("\n🎯 Generated Ideas:")
    for i, idea in enumerate(result['ideas'], 1):
        typer.echo(f"  {i}. {idea}")
    
    typer.echo("\n🔌 Suggested Integrations:")
    if result['integrations']:
        for integration in result['integrations']:
            typer.echo(f"  • {integration['name']} ({integration['type']}) - {integration.get('purpose', '')}")
    else:
        typer.echo("  • No integrations needed")
    
    typer.echo("\n📤 Output Options:")
    for i, output in enumerate(result['outputs'], 1):
        typer.echo(f"  {i}. {output['format']} - {output['description']}")

@app.command()
def assemble(
    name: str,
    idea_index: int = typer.Option(..., help="Selected idea number (1-4)"),
    output_index: int = typer.Option(..., help="Selected output number (1-4)"),
    integrations: Optional[str] = typer.Option(None, help="Integration indices (comma-separated)")
):
    """Assemble agent with selected components"""
    
    # Get the last generated results from blackboard
    from blackboard.blackboard import blackboard
    
    ideas_data = blackboard.read("idea_generator_ideas")
    integrations_data = blackboard.read("integration_suggester_integrations")
    outputs_data = blackboard.read("output_designer_outputs")
    
    if not all([ideas_data, outputs_data]):
        typer.echo("❌ No generated data found. Run 'generate' command first.")
        return
    
    selected_idea = ideas_data['ideas'][idea_index - 1]
    selected_output = outputs_data['outputs'][output_index - 1]
    
    selected_integrations = []
    if integrations and integrations_data.get('integrations'):
        indices = [int(i.strip()) - 1 for i in integrations.split(',')]
        selected_integrations = [integrations_data['integrations'][i] for i in indices]
    
    config = {
        'agent_name': name,
        'selected_idea': selected_idea,
        'selected_integrations': selected_integrations,
        'selected_output': selected_output
    }
    
    result = workflow.assemble_agent(config)
    
    typer.echo(f"\n✅ Agent '{name}' assembled successfully!")
    typer.echo(f"📁 Code generated in: generated_agents/{name.lower().replace(' ', '_')}.py")
    
    # Save generated code to file
    import os
    os.makedirs("generated_agents", exist_ok=True)
    filename = f"generated_agents/{name.lower().replace(' ', '_')}.py"
    with open(filename, 'w') as f:
        f.write(result['agent_code'])
    
    typer.echo(f"🚀 Ready for deployment!")

@app.command()
def export(agent_id: int, format: str = "yaml"):
    """Export agent configuration"""
    try:
        agent_data = workflow.agent_repo.get_agent(agent_id)
        if not agent_data:
            typer.echo(f"❌ Agent {agent_id} not found")
            return
        
        config_str = ConfigLoader.export_agent_config(agent_data, format)
        filename = f"config/export/agent_{agent_id}.{format}"
        
        os.makedirs("config/export", exist_ok=True)
        with open(filename, 'w') as f:
            f.write(config_str)
        
        typer.echo(f"✅ Configuration exported to: {filename}")
    except Exception as e:
        typer.echo(f"❌ Export failed: {e}")

if __name__ == "__main__":
    app()