import streamlit as st
import logging
import matplotlib.pyplot as plt
import sqlite3

from rag import ask_hr
from resume import check_resume
from training import recommend
from database import init_db, save_chat, save_resume

from docx import Document
from PyPDF2 import PdfReader
from pptx import Presentation

# ---------- INIT ----------
init_db()
logging.basicConfig(level=logging.INFO)

st.set_page_config(page_title="AI HR System", layout="wide")

# ---------- SESSION ----------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "chat" not in st.session_state:
    st.session_state.chat = []

# ---------- AGENTS ----------
def chatbot_agent(q):
    return ask_hr(q)

def resume_agent(text):
    return check_resume(text)

def training_agent(skill):
    return recommend(skill)

# ---------- FILE READER ----------
def extract_text(file):
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8")
    elif file.name.endswith(".pdf"):
        reader = PdfReader(file)
        return "".join([p.extract_text() or "" for p in reader.pages])
    elif file.name.endswith(".docx"):
        doc = Document(file)
        return "\n".join([p.text for p in doc.paragraphs])
    elif file.name.endswith(".pptx"):
        prs = Presentation(file)
        text = ""
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
        return text
    return ""

# ---------- LOGIN ----------
if st.session_state.page == "login":
    st.title("🔐 Login")
    user = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if user and password:
            st.session_state.page = "home"
            st.rerun()
        else:
            st.error("Enter details")

# ---------- HOME ----------
elif st.session_state.page == "home":

    col1, col2 = st.columns([8,1])
    with col1:
        st.title("🤖 AI HR Assistant")
    with col2:
        if st.button("Logout"):
            st.session_state.page = "login"

    st.subheader("Key Features")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        if st.button("💬 Chatbot"):
            st.session_state.page = "chatbot"

    with c2:
        if st.button("📄 Resume"):
            st.session_state.page = "resume"

    with c3:
        if st.button("🎯 Training"):
            st.session_state.page = "training"

    with c4:
        if st.button("📊 Dashboard"):
            st.session_state.page = "dashboard"

# ---------- CHATBOT ----------
elif st.session_state.page == "chatbot":

    if st.button("⬅ Back"):
        st.session_state.page = "home"

    st.title("💬 HR Chatbot")

    for msg in st.session_state.chat:
        role = "🧑" if msg["role"] == "user" else "🤖"
        st.write(f"{role}: {msg['text']}")

    user_input = st.text_input("Ask question")

    if st.button("Send"):
        if user_input:
            st.session_state.chat.append({"role": "user", "text": user_input})
            response = chatbot_agent(user_input)

            save_chat(user_input, response)  # DB save

            st.session_state.chat.append({"role": "bot", "text": response})
            st.rerun()

# ---------- RESUME ----------
elif st.session_state.page == "resume":

    if st.button("⬅ Back"):
        st.session_state.page = "home"

    st.title("📄 Resume Checker")

    file = st.file_uploader("Upload Resume", type=["pdf","docx","pptx","txt"])

    if file:
        content = extract_text(file)

        if st.button("Analyze"):
            result, score = resume_agent(content)

            save_resume(score, result)  # DB save

            st.success(f"{result} ({score}%)")

            fig, ax = plt.subplots()
            ax.pie([score, 100-score],
                   labels=["Match", "Remaining"],
                   autopct='%1.1f%%')
            st.pyplot(fig)

# ---------- TRAINING ----------
elif st.session_state.page == "training":

    if st.button("⬅ Back"):
        st.session_state.page = "home"

    st.title("🎯 Training Recommendation")

    skill = st.text_input("Enter skill")

    if st.button("Recommend"):
        if skill:
            st.success(training_agent(skill))

# ---------- DASHBOARD ----------
elif st.session_state.page == "dashboard":

    if st.button("⬅ Back"):
        st.session_state.page = "home"

    st.title("📊 Dashboard")

    conn = sqlite3.connect("hr.db")
    c = conn.cursor()

    # Chat Data
    chat = c.execute("SELECT * FROM chat").fetchall()
    st.subheader("💬 Chat Data")
    st.write(chat)

    # Resume Data
    resume = c.execute("SELECT * FROM resume").fetchall()
    st.subheader("📄 Resume Data")
    st.write(resume)

    # Chart 1: Chat count
    st.subheader("📊 Chat Activity")
    st.bar_chart([len(chat)])

    # Chart 2: Resume scores
    if resume:
        scores = [r[1] for r in resume]
        st.subheader("📊 Resume Scores")
        st.line_chart(scores)

    conn.close()