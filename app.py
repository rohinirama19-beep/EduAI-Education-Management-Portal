import streamlit as st
from database import create_tables

create_tables()

st.set_page_config(
    page_title="EduAI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- HOME ----------------

st.title("🎓 EduAI")
st.subheader("AI-Powered Education Management Portal")

st.write(
    "A smart academic platform that connects students, "
    "teachers and administrators with AI-powered academic intelligence."
)

st.divider()

# Main features
st.subheader("🚀 Platform Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        "### 👨‍🎓 Student\n"
        "Access courses, attendance, assignments, "
        "examinations, results and AI recommendations."
    )

with col2:
    st.success(
        "### 👩‍🏫 Teacher\n"
        "Manage attendance, assignments, examinations, "
        "marks and student intervention."
    )

with col3:
    st.warning(
        "### 👨‍💼 Admin\n"
        "Manage students, teachers, courses and "
        "view academic analytics."
    )

st.divider()

# AI Innovation
st.subheader("🤖 AI Academic Intelligence")

st.write(
    "EduAI analyzes attendance, assignments and examination "
    "performance to identify academic risks and provide "
    "personalized recommendations."
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📊 Health Score", "0–100")

with col2:
    st.metric("⚠️ Risk Detection", "AI")

with col3:
    st.metric("📚 Weak Subjects", "AI")

with col4:
    st.metric("💡 Recommendations", "Personalized")

st.divider()

# Workflow
st.subheader("🔄 How EduAI Works")

st.write(
    "Academic Data  →  AI Analysis  →  Risk Detection  →  "
    "Recommendations  →  Academic Improvement"
)

st.success(
    "🎯 Our goal: Help students identify problems early "
    "and take the right academic action."
)

st.divider()

st.subheader("📌 Get Started")

st.write(
    "Use the sidebar to access the Student, Teacher or "
    "Admin portal."
)