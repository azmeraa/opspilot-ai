import sqlite3
import random
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()
DB_NAME = os.getenv("DB_NAME", "opspilot.db")

def generate_sample_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Clear old sample data if re-running
    cursor.execute("DELETE FROM system_logs")
    cursor.execute("DELETE FROM system_metrics")

    sources = ["OracleDB_Primary", "Postgres_AppServer", "Auth_Microservice", "Payment_Gateway"]
    log_levels = ["INFO", "WARNING", "ERROR", "CRITICAL"]
    
    # Sample realistic log messages
    messages = {
        "INFO": [
            "Connection pool initialized successfully.",
            "Scheduled vacuum complete on table transactions.",
            "User session authenticated for user_id: 8842.",
            "Cache flushed successfully."
        ],
        "WARNING": [
            "High memory usage detected on connection pool (85%).",
            "Query execution time exceeded threshold: 4.2 seconds.",
            "Transient network timeout when pinging replica node."
        ],
        "ERROR": [
            "ORA-02391: exceeded simultaneous sessions per user limit.",
            "Database connection timeout: could not connect to server.",
            "Deadlock detected on table 'orders' while executing transaction."
        ],
        "CRITICAL": [
            "CRITICAL: Out of memory on primary database node. Service degraded.",
            "Disk space usage on /var/lib/postgresql reached 98%.",
            "Storage subsystem failure on SAN volume 04."
        ]
    }

    base_time = datetime.now() - timedelta(hours=24)

    print("Generating simulated enterprise logs and metrics...")

    # Generate 50 log entries over the last 24 hours
    for i in range(50):
        timestamp = base_time + timedelta(minutes=random.randint(1, 1440))
        source = random.choice(sources)
        
        # Weighted random for log levels to make errors realistic
        level = random.choices(log_levels, weights=[60, 20, 15, 5], k=1)[0]
        message = random.choice(messages[level])

        cursor.execute("""
            INSERT INTO system_logs (timestamp, source_system, log_level, message)
            VALUES (?, ?, ?, ?)
        """, (timestamp.strftime('%Y-%m-%d %H:%M:%S'), source, level, message))

    # Generate 24 hourly system metrics records
    for i in range(24):
        timestamp = base_time + timedelta(hours=i)
        server = "Primary-DB-Node-01"
        cpu = round(random.uniform(20.0, 95.0), 2)
        memory = round(random.uniform(40.0, 99.0), 2)
        conns = random.randint(50, 500)
        slow_queries = random.randint(0, 15)

        cursor.execute("""
            INSERT INTO system_metrics (timestamp, server_name, cpu_usage_pct, memory_usage_pct, active_db_connections, slow_queries_count)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (timestamp.strftime('%Y-%m-%d %H:%M:%S'), server, cpu, memory, conns, slow_queries))

    conn.commit()
    conn.close()
    print("Sample logs and metrics successfully generated!")

if __name__ == "__main__":
    generate_sample_data()