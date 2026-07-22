import sqlite3
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
DB_NAME = os.getenv("DB_NAME", "opspilot.db")

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 1. System Logs Table (Captures raw enterprise server/DB logs)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            source_system TEXT NOT NULL,
            log_level TEXT NOT NULL, -- INFO, WARNING, ERROR, CRITICAL
            message TEXT NOT NULL
        )
    """)

    # 2. System Metrics Table (Tracks CPU, memory, database connections)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_metrics (
            metric_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            server_name TEXT NOT NULL,
            cpu_usage_pct REAL,
            memory_usage_pct REAL,
            active_db_connections INTEGER,
            slow_queries_count INTEGER
        )
    """)

    # 3. Incidents Table (Stores AI-prioritized anomalies and root causes)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            incident_id INTEGER PRIMARY KEY AUTOINCREMENT,
            detected_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            severity TEXT NOT NULL, -- Low, Medium, High, Critical
            title TEXT NOT NULL,
            root_cause TEXT,
            recommended_action TEXT,
            status TEXT DEFAULT 'Open'
        )
    """)

    conn.commit()
    conn.close()
    print(f"Database '{DB_NAME}' and all tables created successfully!")

if __name__ == "__main__":
    init_db()