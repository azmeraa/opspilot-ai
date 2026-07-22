import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()
DB_NAME = os.getenv("DB_NAME", "opspilot.db")

def analyze_logs():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Clear old incidents to fresh-run analysis
    cursor.execute("DELETE FROM incidents")

    # Fetch errors and critical logs from system_logs
    cursor.execute("""
        SELECT log_id, timestamp, source_system, log_level, message 
        FROM system_logs 
        WHERE log_level IN ('ERROR', 'CRITICAL')
        ORDER BY timestamp DESC
    """)
    error_logs = cursor.fetchall()

    print(f"Analyzing {len(error_logs)} error/critical log entries...")

    incident_count = 0
    for log in error_logs:
        log_id, timestamp, source, level, message = log
        
        # Determine severity and mock AI insights based on the error content
        if "CRITICAL" in level or "Out of memory" in message or "failure" in message:
            severity = "Critical"
            root_cause = f"Severe infrastructure or resource exhaustion detected in {source}."
            action = "Immediate scale-up required, restart affected daemon, and notify on-call SRE team."
        elif "ORA-" in message or "deadlock" in message.lower():
            severity = "High"
            root_cause = "Database contention, session limit exhaustion, or transaction locking conflict."
            action = "Kill blocking session IDs, optimize locking queries, and review connection pool limits."
        else:
            severity = "Medium"
            root_cause = "Transient network issue or resource warning."
            action = "Monitor retry queues and check downstream service health."

        title = f"Incident from {source}: {message[:45]}..."

        # Insert processed incident into the incidents table
        cursor.execute("""
            INSERT INTO incidents (detected_at, severity, title, root_cause, recommended_action, status)
            VALUES (?, ?, ?, ?, ?, 'Open')
        """, (timestamp, severity, title, root_cause, action))
        
        incident_count += 1

    conn.commit()
    conn.close()
    print(f"Successfully processed logs and logged {incident_count} prioritized incidents!")

if __name__ == "__main__":
    analyze_logs()