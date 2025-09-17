from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from llm.llm_client import llm_client

class IdeaGenerator(BaseAgent):
    def __init__(self):
        super().__init__("idea_generator")
    
    def execute(self, prompt: str) -> Dict[str, Any]:
        idea_prompt = f"""
        Given this user prompt: "{prompt}"
        
        Generate exactly 4 variations of this idea that are closely related but offer different approaches or perspectives.
        Each variation should be practical and implementable.
        
        Format your response as:
        1. [First variation]
        2. [Second variation]
        3. [Third variation]
        4. [Fourth variation]
        """
        
        response = llm_client._call(idea_prompt)
        ideas = self._parse_ideas(response)
        
        result = {
            'original_prompt': prompt,
            'ideas': ideas,
            'count': len(ideas)
        }
        
        self.write_to_blackboard("ideas", result)
        return result
    
    def _parse_ideas(self, response: str) -> List[str]:
        lines = response.strip().split('\n')
        ideas = []
        for line in lines:
            line = line.strip()
            if line and (line.startswith(('1.', '2.', '3.', '4.')) or line.startswith(('-', '*'))):
                idea = line.split('.', 1)[-1].strip() if '.' in line else line[1:].strip()
                ideas.append(idea)
        return ideas[:4]