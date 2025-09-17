from typing import Dict, Any, List
import threading
from datetime import datetime

class Blackboard:
    def __init__(self):
        self._data = {}
        self._lock = threading.RLock()
        self._observers = []
    
    def write(self, key: str, value: Any):
        with self._lock:
            self._data[key] = {
                'value': value,
                'timestamp': datetime.now(),
                'version': self._data.get(key, {}).get('version', 0) + 1
            }
            self._notify_observers(key, value)
    
    def read(self, key: str) -> Any:
        with self._lock:
            return self._data.get(key, {}).get('value')
    
    def exists(self, key: str) -> bool:
        with self._lock:
            return key in self._data
    
    def get_all_keys(self) -> List[str]:
        with self._lock:
            return list(self._data.keys())
    
    def subscribe(self, observer):
        self._observers.append(observer)
    
    def _notify_observers(self, key: str, value: Any):
        for observer in self._observers:
            observer.on_blackboard_update(key, value)

# Global blackboard instance
blackboard = Blackboard()