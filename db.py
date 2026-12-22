import random
import string
import sqlite3
import os
from dotenv import load_dotenv
load_dotenv()

db_name = os.environ.get("DB_NAME") or "default.db"

class Db:
    def __init__(self):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

    def close(self):
        self.conn.close()

    def commit(self):
        self.conn.commit()

    def add_message(self, content, role, user_id):
        self.cursor.execute(
            "INSERT INTO llm_messages (content, role, user_id) VALUES (?, ?, ?)",
            (content, role, user_id)
        )
        self.commit()

    def list_message(self, user_id):
        result = self.cursor.execute(
            "SELECT role, content FROM llm_messages WHERE user_id = ?",
            (user_id,)
        )
        return [
            {
                "role": r[0],
                "content": r[1]                    
            } for r in result.fetchall()
        ]
        
    
