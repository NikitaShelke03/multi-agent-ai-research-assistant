# 🤖 Multi-Agent AI Research Assistant (Agentic AI)

## 🚀 Overview
This project implements a Multi-Agent AI system that performs intelligent research using multiple agents such as Planner, Research, and Writer.

## 🧠 Features
- Multi-Agent Architecture
- Retrieval-Augmented Generation (RAG)
- Context-aware responses using FAISS
- LangGraph-based workflow orchestration
- Streamlit UI

## ⚙️ Tech Stack
- Python
- LangChain & LangGraph
- FAISS (Vector Database)
- HuggingFace Transformers
- Streamlit

## 🧩 Architecture
User Query → Planner Agent → Research Agent (RAG) → Writer Agent → Response

## ▶️ Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py