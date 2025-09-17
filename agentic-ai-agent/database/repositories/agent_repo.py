from typing import Dict, Any, List, Optional
from database.db_client import db_client
import json

class AgentRepository:
    def __init__(self):
        self.db = db_client
    
    def create_agent(self, agent_data: Dict[str, Any]) -> int:
        session = self.db.get_session()
        try:
            cursor = session.execute(
                """
                INSERT INTO agents (name, prompt, version)
                VALUES (%s, %s, %s)
                RETURNING id
                """,
                (agent_data['name'], agent_data['prompt'], 1)
            )
            agent_id = cursor.fetchone()[0]
            session.commit()
            return agent_id
        finally:
            self.db.close_session(session)
    
    def get_agent(self, agent_id: int) -> Optional[Dict[str, Any]]:
        session = self.db.get_session()
        try:
            cursor = session.execute(
                "SELECT * FROM agents WHERE id = %s",
                (agent_id,)
            )
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'version': row[2],
                    'prompt': row[3],
                    'created_at': row[4],
                    'updated_at': row[5]
                }
            return None
        finally:
            self.db.close_session(session)
    
    def save_ideas(self, agent_id: int, ideas: List[str]):
        session = self.db.get_session()
        try:
            for i, idea in enumerate(ideas, 1):
                session.execute(
                    """
                    INSERT INTO ideas (agent_id, variation_number, content)
                    VALUES (%s, %s, %s)
                    """,
                    (agent_id, i, idea)
                )
            session.commit()
        finally:
            self.db.close_session(session)
    
    def save_integrations(self, agent_id: int, integrations: List[Dict[str, Any]]):
        session = self.db.get_session()
        try:
            for integration in integrations:
                session.execute(
                    """
                    INSERT INTO integrations (agent_id, type, name, description, config)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (agent_id, integration['type'], integration['name'], 
                     integration.get('purpose', ''), json.dumps(integration))
                )
            session.commit()
        finally:
            self.db.close_session(session)
    
    def save_outputs(self, agent_id: int, outputs: List[Dict[str, Any]]):
        session = self.db.get_session()
        try:
            for i, output in enumerate(outputs, 1):
                session.execute(
                    """
                    INSERT INTO outputs (agent_id, option_number, format, description)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (agent_id, i, output['format'], output['description'])
                )
            session.commit()
        finally:
            self.db.close_session(session)