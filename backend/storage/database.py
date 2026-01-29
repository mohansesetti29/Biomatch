import sqlite3
import os
from typing import List, Dict

class PredictionDatabase:
    def __init__(self, db_path: str = "storage/predictions.db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence TEXT NOT NULL,
                label TEXT NOT NULL,
                confidence REAL NOT NULL,
                timestamp TEXT NOT NULL
            )
            """
        )
        self.conn.commit()

    def save(self, sequence: str, label: str, confidence: float, timestamp: str):
        self.conn.execute(
            "INSERT INTO predictions (sequence, label, confidence, timestamp) VALUES (?, ?, ?, ?)",
            (sequence, label, confidence, timestamp),
        )
        self.conn.commit()

    def get_recent(self, limit: int = 10) -> List[Dict]:
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT sequence, label, confidence, timestamp
            FROM predictions
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        )
        rows = cursor.fetchall()
        return [
            {
                "sequence_length": len(seq),
                "label": label,
                "confidence": confidence,
                "timestamp": timestamp,
            }
            for seq, label, confidence, timestamp in rows
        ]

    def get_stats(self) -> Dict:
        cursor = self.conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM predictions")
        total = cursor.fetchone()[0]

        cursor.execute(
            """
            SELECT label, COUNT(*) 
            FROM predictions 
            GROUP BY label
            """
        )
        per_label = {label: count for label, count in cursor.fetchall()}

        return {
            "total_predictions": total,
            "per_label_distribution": per_label,
        }
