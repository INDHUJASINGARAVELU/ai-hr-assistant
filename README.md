#  AI HR Assistant System

##  Overview

This project is an intelligent HR management system that automates HR operations using AI techniques such as Retrieval-Augmented Generation (RAG). The system helps in answering HR queries, screening resumes, and recommending training programs.

---

##  Features

*  HR Chatbot (RAG-based)
*  Resume Screening System
*  Training Recommendation Engine
*  Simple Login System

---

##  Concepts Used

* RAG (Retrieval-Augmented Generation)
* Multi-Agent Architecture (Chatbot, Resume, Training modules)
* Guardrails (input validation)
* Observability (logging)

---

##  Technologies Used

* Python
* Streamlit (Frontend)
* Ollama (LLM)
* LangChain

---

##  How to Run

1. Install dependencies:

```
pip install streamlit langchain ollama matplotlib python-docx PyPDF2 python-pptx
```

2. Start Ollama:

```
ollama run llama3
```

3. Run the app:

```
streamlit run app.py
```

---

##  Architecture

User → Streamlit UI → Agents
→ Chatbot Agent (RAG + HR Policy)
→ Resume Agent (Skill Matching)
→ Training Agent (Recommendation System)

---

##  Testing

Basic unit testing is implemented for resume scoring module.

---

##  Output

* HR queries answered using AI
* Resume score with visualization
* Training suggestions based on skills

---

##  Conclusion

This system demonstrates how AI can automate HR processes using RAG and modular agent-based design.
