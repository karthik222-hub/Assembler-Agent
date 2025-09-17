from agents.integration_suggester import IntegrationSuggester
from llm.llm_client import llm_client

# Test the full flow
suggester = IntegrationSuggester()
prompt = "I want a chatbot that helps with mathematics"

# Test LLM response
llm_response = llm_client._call(f'For this AI agent idea: "{prompt}" suggest the best integration')
print("LLM Response:")
print(repr(llm_response))
print()

# Test parsing
parsed = suggester._parse_integrations(llm_response)
print("Parsed integrations:")
print(parsed)
print()

# Test full execution
result = suggester.execute(prompt)
print("Full result:")
print(result)