"""
Database models for SkillNavigator application.
"""
import sqlite3
import json
from datetime import datetime
from typing import Dict, Any, List, Optional
from pathlib import Path

class DatabaseManager:
    """Manages SQLite database operations."""
    
    def __init__(self, db_path: str = "skillnavigator.db"):
        """Initialize database connection."""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database tables."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # User sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT UNIQUE NOT NULL,
                    user_skills TEXT,
                    user_interests TEXT,
                    user_goals TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Career recommendations table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS career_recommendations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    career_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES user_sessions (session_id)
                )
            """)
            
            # Learning resources table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS learning_resources (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    resource_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES user_sessions (session_id)
                )
            """)
            
            # Chat history table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    message TEXT,
                    response TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES user_sessions (session_id)
                )
            """)
            
            conn.commit()
    
    def create_session(self, session_id: str, skills: str, interests: str, goals: str) -> bool:
        """Create a new user session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT OR REPLACE INTO user_sessions 
                    (session_id, user_skills, user_interests, user_goals, updated_at)
                    VALUES (?, ?, ?, ?, ?)
                """, (session_id, skills, interests, goals, datetime.now()))
                conn.commit()
                return True
        except Exception as e:
            print(f"Error creating session: {e}")
            return False
    
    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a user session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT * FROM user_sessions WHERE session_id = ?
                """, (session_id,))
                row = cursor.fetchone()
                
                if row:
                    return {
                        "id": row[0],
                        "session_id": row[1],
                        "user_skills": row[2],
                        "user_interests": row[3],
                        "user_goals": row[4],
                        "created_at": row[5],
                        "updated_at": row[6]
                    }
                return None
        except Exception as e:
            print(f"Error retrieving session: {e}")
            return None
    
    def save_career_recommendations(self, session_id: str, recommendations: List[Dict[str, Any]]) -> bool:
        """Save career recommendations for a session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO career_recommendations (session_id, career_data)
                    VALUES (?, ?)
                """, (session_id, json.dumps(recommendations)))
                conn.commit()
                return True
        except Exception as e:
            print(f"Error saving career recommendations: {e}")
            return False
    
    def get_career_recommendations(self, session_id: str) -> List[Dict[str, Any]]:
        """Retrieve career recommendations for a session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT career_data FROM career_recommendations 
                    WHERE session_id = ? ORDER BY created_at DESC LIMIT 1
                """, (session_id,))
                row = cursor.fetchone()
                
                if row:
                    return json.loads(row[0])
                return []
        except Exception as e:
            print(f"Error retrieving career recommendations: {e}")
            return []
    
    def save_learning_resources(self, session_id: str, resources: List[Dict[str, Any]]) -> bool:
        """Save learning resources for a session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO learning_resources (session_id, resource_data)
                    VALUES (?, ?)
                """, (session_id, json.dumps(resources)))
                conn.commit()
                return True
        except Exception as e:
            print(f"Error saving learning resources: {e}")
            return False
    
    def get_learning_resources(self, session_id: str) -> List[Dict[str, Any]]:
        """Retrieve learning resources for a session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT resource_data FROM learning_resources 
                    WHERE session_id = ? ORDER BY created_at DESC LIMIT 1
                """, (session_id,))
                row = cursor.fetchone()
                
                if row:
                    return json.loads(row[0])
                return []
        except Exception as e:
            print(f"Error retrieving learning resources: {e}")
            return []
    
    def save_chat_message(self, session_id: str, message: str, response: str) -> bool:
        """Save a chat message and response."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO chat_history (session_id, message, response)
                    VALUES (?, ?, ?)
                """, (session_id, message, response))
                conn.commit()
                return True
        except Exception as e:
            print(f"Error saving chat message: {e}")
            return False
    
    def get_chat_history(self, session_id: str) -> List[Dict[str, Any]]:
        """Retrieve chat history for a session."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT message, response, timestamp FROM chat_history 
                    WHERE session_id = ? ORDER BY timestamp ASC
                """, (session_id,))
                rows = cursor.fetchall()
                
                return [
                    {
                        "message": row[0],
                        "response": row[1],
                        "timestamp": row[2]
                    }
                    for row in rows
                ]
        except Exception as e:
            print(f"Error retrieving chat history: {e}")
            return []

# Global database manager instance
db_manager = DatabaseManager()
