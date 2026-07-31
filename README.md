# 🚨 AI Incident Root Cause Analyzer

An AI-powered Incident Root Cause Analysis (RCA) system that automatically analyzes application and infrastructure logs, identifies potential root causes, classifies incident severity, and recommends remediation steps using Large Language Models (LLMs).

---

## 📌 Overview

Modern IT systems generate thousands of logs every day, making manual incident investigation time-consuming and error-prone.

The **AI Incident Root Cause Analyzer** automates this process by allowing users to upload log files through a simple web interface. The system analyzes the logs using an LLM, detects the probable root cause, assigns an incident severity level, and generates actionable recommendations.

---

## ✨ Features

- 📂 Upload application or infrastructure log files
- 🤖 AI-powered Root Cause Analysis using LLMs
- 🔥 Automatic Incident Severity Detection
- 📊 Interactive Incident Analytics Dashboard
- 📈 Severity Distribution Visualization
- 📄 Download Incident Analysis Report
- 🌐 REST API built with FastAPI
- 🎨 Interactive Streamlit User Interface
- ⚡ Real-time log processing

---

## 🏗️ System Architecture

```
          Log File
              │
              ▼
      Streamlit Frontend
              │
      HTTP POST Request
              │
              ▼
        FastAPI Backend
              │
              ▼
      Log Preprocessing
              │
              ▼
      AI/LLM Analysis
              │
      ┌───────┴────────┐
      ▼                ▼
Severity Detection   Root Cause
      │                │
      └───────┬────────┘
              ▼
      Incident Report
              │
              ▼
 Streamlit Dashboard
```

---

# 🛠 Tech Stack

### Programming Language

- Python

### Backend

- FastAPI
- Uvicorn

### Frontend

- Streamlit

### AI / Machine Learning

- Ollama
- Llama
- Hugging Face Transformers
- Prompt Engineering

### Data Processing

- Pandas

### Data Visualization

- Plotly

### Report Generation

- Streamlit Download Button

---

# 📁 Project Structure

```
AI-Incident-RCA/
│
├── backend/
│   ├── main.py
│   ├── analyzer.py
│   └── severity.py
│
├── frontend/
│   └── app.py
│
├── sample_logs.txt
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/AI-Incident-RCA.git

cd AI-Incident-RCA
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Install Ollama

Download and install:

https://ollama.com

---

## 5️⃣ Pull Llama Model

```bash
ollama pull llama3
```

or

```bash
ollama pull llama3.2
```

---

## 6️⃣ Start Ollama

```bash
ollama serve
```

---

## 7️⃣ Start Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

---

## 8️⃣ Start Frontend

Open another terminal

```bash
streamlit run frontend/app.py
```

Frontend URL

```
http://localhost:8501
```

---

# 🚀 Usage

1. Launch the Streamlit application.
2. Upload a log file.
3. Wait for AI analysis.
4. View:

- Incident Severity
- Root Cause
- Recommended Fix
- Incident Analytics

5. Download the generated report.

---

# 📊 Sample Output

### Severity

```
Critical
```

### Root Cause

```
High CPU utilization caused Kubernetes pod restart due to
resource exhaustion.
```

### Recommended Fix

```
Increase CPU limits, monitor pod utilization,
and optimize workload scheduling.
```

---

# 📈 Future Enhancements

- Multi-file log analysis
- PDF Report Generation
- Email Notifications
- Database Integration
- User Authentication
- Incident History
- Cloud Deployment
- Kubernetes Monitoring
- Grafana Integration
- Elasticsearch Integration
- Real-time Log Streaming

---

# 🎯 Learning Outcomes

This project helped in gaining practical experience with:

- FastAPI Development
- REST API Design
- Streamlit Dashboard Development
- Large Language Models (LLMs)
- Ollama Integration
- Log Analysis
- Incident Management
- Root Cause Analysis
- Prompt Engineering
- Data Visualization

---

# 👩‍💻 Author

**Supriya Bhade**

Bachelor of Engineering (Computer Engineering)

Interested in:

- Artificial Intelligence
- Machine Learning
- Python Development
- Generative AI
- AI Engineering

GitHub:
https://github.com/yourusername

LinkedIn:
https://linkedin.com/in/yourprofile

---

# ⭐ If you found this project useful, consider giving it a Star!
