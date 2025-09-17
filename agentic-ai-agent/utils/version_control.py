from typing import Dict, Any, List, Optional
from database.db_client import db_client
import json
from datetime import datetime

class VersionControl:
    def __init__(self):
        self.db = db_client
    
    def create_version(self, agent_id: int, config: Dict[str, Any], changelog: str = "") -> int:
        """Create a new version of an agent"""
        session = self.db.get_session()
        try:
            # Get current version number
            cursor = session.execute(
                "SELECT MAX(version_number) FROM versions WHERE agent_id = %s",
                (agent_id,)
            )
            current_version = cursor.fetchone()[0] or 0
            new_version = current_version + 1
            
            # Insert new version
            cursor = session.execute(
                """
                INSERT INTO versions (agent_id, version_number, changelog, config)
                VALUES (%s, %s, %s, %s)
                RETURNING id
                """,
                (agent_id, new_version, changelog, json.dumps(config))
            )
            version_id = cursor.fetchone()[0]
            
            # Update agent version
            session.execute(
                "UPDATE agents SET version = %s, updated_at = %s WHERE id = %s",
                (new_version, datetime.now(), agent_id)
            )
            
            session.commit()
            return version_id
        finally:
            self.db.close_session(session)
    
    def get_version_history(self, agent_id: int) -> List[Dict[str, Any]]:
        """Get version history for an agent"""
        session = self.db.get_session()
        try:
            cursor = session.execute(
                """
                SELECT version_number, changelog, config, created_at
                FROM versions 
                WHERE agent_id = %s 
                ORDER BY version_number DESC
                """,
                (agent_id,)
            )
            
            versions = []
            for row in cursor.fetchall():
                versions.append({
                    'version': row[0],
                    'changelog': row[1],
                    'config': json.loads(row[2]) if row[2] else {},
                    'created_at': row[3].isoformat() if row[3] else None
                })
            
            return versions
        finally:
            self.db.close_session(session)
    
    def rollback_to_version(self, agent_id: int, target_version: int) -> bool:
        """Rollback agent to a specific version"""
        session = self.db.get_session()
        try:
            # Get target version config
            cursor = session.execute(
                """
                SELECT config FROM versions 
                WHERE agent_id = %s AND version_number = %s
                """,
                (agent_id, target_version)
            )
            row = cursor.fetchone()
            if not row:
                return False
            
            target_config = json.loads(row[0]) if row[0] else {}
            
            # Create rollback version
            rollback_changelog = f"Rollback to version {target_version}"
            self.create_version(agent_id, target_config, rollback_changelog)
            
            return True
        finally:
            self.db.close_session(session)
    
    def get_version_diff(self, agent_id: int, version1: int, version2: int) -> Dict[str, Any]:
        """Compare two versions and return differences"""
        session = self.db.get_session()
        try:
            cursor = session.execute(
                """
                SELECT version_number, config FROM versions 
                WHERE agent_id = %s AND version_number IN (%s, %s)
                ORDER BY version_number
                """,
                (agent_id, version1, version2)
            )
            
            rows = cursor.fetchall()
            if len(rows) != 2:
                return {}
            
            config1 = json.loads(rows[0][1]) if rows[0][1] else {}
            config2 = json.loads(rows[1][1]) if rows[1][1] else {}
            
            return {
                'version1': version1,
                'version2': version2,
                'config1': config1,
                'config2': config2,
                'differences': self._find_differences(config1, config2)
            }
        finally:
            self.db.close_session(session)
    
    def _find_differences(self, config1: Dict, config2: Dict) -> List[Dict[str, Any]]:
        """Find differences between two configurations"""
        differences = []
        
        all_keys = set(config1.keys()) | set(config2.keys())
        
        for key in all_keys:
            val1 = config1.get(key)
            val2 = config2.get(key)
            
            if val1 != val2:
                differences.append({
                    'key': key,
                    'old_value': val1,
                    'new_value': val2,
                    'change_type': 'modified' if key in config1 and key in config2 
                                 else 'added' if key in config2 
                                 else 'removed'
                })
        
        return differences