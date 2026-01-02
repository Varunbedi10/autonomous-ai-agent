# memory/long_term.py

import sqlite3
import json


class LongTermMemory:
    def __init__(self, db_path="memory/agent_memory.db"):
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS experiences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                step TEXT,
                tool TEXT,
                input TEXT,
                success INTEGER,
                reason TEXT
            )
        """)
        self.conn.commit()

    def store(self, step: str, tool: str, tool_input: dict, success: bool, reason: str):
        self.conn.execute(
            "INSERT INTO experiences (step, tool, input, success, reason) VALUES (?, ?, ?, ?, ?)",
            (step, tool, json.dumps(tool_input), int(success), reason)
        )
        self.conn.commit()

    def fetch_failures(self, step: str):
        cursor = self.conn.execute(
            "SELECT tool, input, reason FROM experiences WHERE step = ? AND success = 0",
            (step,)
        )
        return cursor.fetchall()

    def fetch_failure_inputs(self, step: str, tool: str):
        cursor = self.conn.execute(
        """
        SELECT input, reason
        FROM experiences
        WHERE step = ? AND tool = ? AND success = 0
        """,
        (step, tool)
        )
        return cursor.fetchall()
