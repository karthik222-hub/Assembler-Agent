from abc import ABC, abstractmethod
from typing import Any, Dict
from datetime import datetime
from blackboard.blackboard import blackboard

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.blackboard = blackboard
    
    @abstractmethod
    def execute(self, input_data: Any) -> Dict[str, Any]:
        pass
    
    def write_to_blackboard(self, key: str, value: Any):
        self.blackboard.write(f"{self.name}_{key}", value)
    
    def read_from_blackboard(self, key: str) -> Any:
        return self.blackboard.read(key)
    
    def log_execution(self, result: Dict[str, Any]):
        self.write_to_blackboard("last_execution", {
            'agent': self.name,
            'result': result,
            'timestamp': str(datetime.now())
        })