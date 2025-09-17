from typing import Dict, Any
import time
from datetime import datetime
from database.db_client import db_client

class MetricsTracker:
    def __init__(self):
        self.db = db_client
        self.start_times = {}
    
    def start_tracking(self, operation_id: str):
        """Start tracking an operation"""
        self.start_times[operation_id] = time.time()
    
    def end_tracking(self, operation_id: str, agent_id: int = None, success: bool = True, cost: float = 0.0):
        """End tracking and save metrics"""
        if operation_id not in self.start_times:
            return
        
        execution_time = (time.time() - self.start_times[operation_id]) * 1000  # Convert to ms
        success_rate = 100.0 if success else 0.0
        
        if agent_id:
            self._save_metrics(agent_id, execution_time, cost, success_rate)
        
        del self.start_times[operation_id]
        
        return {
            'execution_time_ms': execution_time,
            'cost_usd': cost,
            'success_rate': success_rate,
            'timestamp': datetime.now().isoformat()
        }
    
    def _save_metrics(self, agent_id: int, execution_time: float, cost: float, success_rate: float):
        """Save metrics to database"""
        session = self.db.get_session()
        try:
            session.execute(
                """
                INSERT INTO metrics (agent_id, execution_time_ms, cost_usd, success_rate)
                VALUES (%s, %s, %s, %s)
                """,
                (agent_id, int(execution_time), cost, success_rate)
            )
            session.commit()
        finally:
            self.db.close_session(session)
    
    def get_agent_metrics(self, agent_id: int) -> Dict[str, Any]:
        """Get aggregated metrics for an agent"""
        session = self.db.get_session()
        try:
            cursor = session.execute(
                """
                SELECT 
                    AVG(execution_time_ms) as avg_time,
                    SUM(cost_usd) as total_cost,
                    AVG(success_rate) as avg_success_rate,
                    COUNT(*) as total_executions
                FROM metrics 
                WHERE agent_id = %s
                """,
                (agent_id,)
            )
            row = cursor.fetchone()
            if row:
                return {
                    'average_execution_time_ms': float(row[0] or 0),
                    'total_cost_usd': float(row[1] or 0),
                    'average_success_rate': float(row[2] or 0),
                    'total_executions': int(row[3] or 0)
                }
            return {}
        finally:
            self.db.close_session(session)

metrics_tracker = MetricsTracker()