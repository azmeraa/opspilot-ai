# 🤖 OpsPilot AI: Autonomous Incident Intelligence and Operations Copilot

**OpsPilot AI** is an AI-powered operations copilot and incident intelligence platform designed for enterprise IT, database administration, and Site Reliability Engineering (SRE) teams. It bridges the gap between raw infrastructure telemetry and rapid root-cause remediation.

---

## 🛠️ Built with IBM Bob (AI Development Partner)
This project was designed, architected, and built using **IBM Bob** as the primary AI development partner. IBM Bob assisted across the entire software development lifecycle:
* **Architecture Planning:** Structuring the modular Python backend (`database.py`, `generator.py`, `analyzer.py`).
* **Workflow & Code Generation:** Rapidly developing SQLite schemas and multi-tab Streamlit interface components (`app.py`).
* **Debugging & Risk Logic:** Iteratively refining the anomaly detection engine to automatically prioritize database and infrastructure threats.

---

## 🚀 Problem Statement & Challenge Fit (Wildcard Challenge: Future of Work)
Enterprise IT teams and database administrators waste critical hours sifting through noisy infrastructure logs (like ORA- errors, memory drops, and slow query spikes). **OpsPilot AI** automates this workflow, acting as an AI co-worker that transforms raw data into actionable decision intelligence.

---

## 🏗️ Technical Architecture & Tech Stack
* **Development Partner:** IBM Bob
* **Backend:** Python, SQLite
* **Data Processing:** Pandas, Datetime simulation libraries
* **Dashboard & UI:** Streamlit
* **Version Control:** Public GitHub Repository

---

## ⚙️ Project File Structure
```text
opspilot-ai/
│
├── venv/                 # Python Virtual Environment
├── opspilot.db           # SQLite database for logs, metrics, and incidents
├── database.py           # Schema initialization script
├── generator.py          # Enterprise log & metric simulator
├── analyzer.py           # Anomaly detection & risk prioritization engine
├── app.py                # Streamlit UI Dashboard & Copilot Chat
├── .env                  # Environment configuration
└── README.md             # Project documentation