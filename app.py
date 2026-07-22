import streamlit as st
import sqlite3
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()
DB_NAME = os.getenv("DB_NAME", "opspilot.db")

# Page Config
st.set_page_config(
    page_title="OpsPilot AI - Autonomous Operations Copilot",
    page_icon="🤖",
    layout="wide"
)

# Helper function to load data from SQLite
def run_query(query):
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# Main Title & Header
st.title("🤖 OpsPilot AI: Autonomous Incident Intelligence")
st.markdown("### *AI-Powered Operations Copilot for Enterprise IT & Database Teams*")
st.markdown("---")

# Sidebar navigation
st.sidebar.header("Navigation")
menu = st.sidebar.selectbox("Choose View", ["Operations Dashboard", "Incident Management", "AI Copilot Chat"])

if menu == "Operations Dashboard":
    st.subheader("📊 Real-Time System Metrics & Health")
    
    # Fetch metrics
    metrics_df = run_query("SELECT * FROM system_metrics ORDER BY timestamp DESC LIMIT 24")
    
    if not metrics_df.empty:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Avg CPU Usage", f"{metrics_df['cpu_usage_pct'].mean():.1f}%")
        col2.metric("Avg Memory Usage", f"{metrics_df['memory_usage_pct'].mean():.1f}%")
        col3.metric("Peak DB Connections", int(metrics_df['active_db_connections'].max()))
        col4.metric("Total Slow Queries", int(metrics_df['slow_queries_count'].sum()))

        st.markdown("#### CPU & Memory Trend Over Time")
        chart_data = metrics_df.set_index('timestamp')[['cpu_usage_pct', 'memory_usage_pct']]
        st.line_chart(chart_data)
    else:
        st.warning("No system metrics found. Run generator.py first!")

elif menu == "Incident Management":
    st.subheader("🚨 Prioritized Incidents & Anomalies")
    
    incidents_df = run_query("SELECT * FROM incidents ORDER BY detected_at DESC")
    
    if not incidents_df.empty:
        # Display summary counts
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Incidents", len(incidents_df))
        c2.metric("Critical / High Severity", len(incidents_df[incidents_df['severity'].isin(['Critical', 'High'])]))
        c3.metric("Open Status", len(incidents_df[incidents_df['status'] == 'Open']))

        st.markdown("### Active Incident Queue")
        st.dataframe(incidents_df, use_container_width=True)
    else:
        st.warning("No incidents found. Run analyzer.py first!")

elif menu == "AI Copilot Chat":
    st.subheader("💬 OpsPilot Assistant")
    st.markdown("Ask questions about your logs, request root-cause analysis, or get recommended commands.")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask OpsPilot anything (e.g., 'What caused the recent database connection timeout?')"):
        # Display user message in chat message container
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Generate a smart mock/AI response based on context
        response = f"Analyzing your query regarding: *'{prompt}'*... Based on recent system logs, this correlates with high connection pool exhaustion. Recommendation: Review active session counts and optimize transaction locks."
        
        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})