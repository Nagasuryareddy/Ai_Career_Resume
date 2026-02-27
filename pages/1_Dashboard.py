
import streamlit as st
import pdfplumber
import matplotlib.pyplot as plt
import re
from streamlit_cookies_manager import EncryptedCookieManager

from ai_engine import analyze_resume
from nlp_engine import extract_skills
from history_manager import save_analysis
from database import logout_user


# ---------------- COOKIE ----------------
cookies = EncryptedCookieManager(
    prefix="career_ai_",
    password="super_secret_password_123"
)

if not cookies.ready():
    st.stop()

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("app.py")


# ---------------- SIDEBAR ----------------
st.sidebar.success(f"👋 Welcome {st.session_state.email}")

if st.sidebar.button("🚪 Logout"):
    logout_user(st.session_state.email)
    cookies.pop("auth_token")
    cookies.save()
    st.session_state.logged_in = False
    st.session_state.email = None
    st.switch_page("app.py")


# ---------------- HEADER ----------------
st.markdown("## 🚀 Advanced Resume Analytics Dashboard")
st.markdown("AI-powered career intelligence at your fingertips.")


# ---------------- UPLOAD ----------------
file = st.file_uploader("📄 Upload Resume (PDF only)", type=["pdf"])

if file:

    with st.spinner("Reading Resume..."):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

    st.success("Resume Loaded Successfully ✅")

    if st.button("🚀 Analyze Resume"):

        with st.spinner("Analyzing with AI..."):
            result = analyze_resume(text)

        skills = extract_skills(text)
        save_analysis(st.session_state.email, result)

        # Save session
        st.session_state.analysis = result
        st.session_state.skills = skills

        # ---------------- SCORE EXTRACTION ----------------
        score_match = re.search(r'(\d{2,3})', result)
        score = int(score_match.group(1)) if score_match else 75

        # ---------------- DASHBOARD GRID ----------------
        col1, col2, col3 = st.columns(3)

        col1.metric("📊 Resume Score", f"{score}/100")
        col2.metric("🛠 Skills Identified", len(skills))
        col3.metric("📈 Career Readiness", f"{min(score+5,100)}%")

        st.markdown("---")

        # ---------------- SUMMARY CARD ----------------
        st.markdown("### 📋 AI Professional Analysis")
        with st.container():
            st.markdown(result)

        st.markdown("---")

        # ---------------- SKILLS SECTION ----------------
        if skills:
            st.markdown("### 🛠 Extracted Skills")

            skill_cols = st.columns(len(skills))
            for i, skill in enumerate(skills):
                skill_cols[i].metric(skill, "✔")

            # PIE CHART
            st.markdown("### 📊 Skill Distribution")

            fig = plt.figure()
            plt.pie([1]*len(skills), labels=skills, autopct='%1.1f%%')
            st.pyplot(fig)

        st.markdown("---")

        # ---------------- RELATED TOPICS ----------------
        st.markdown("### 🎯 Recommended Career Domains")

        related_topics = []

        if "Machine Learning" in skills:
            related_topics.append("AI Engineer")
        if "Python" in skills:
            related_topics.append("Backend Developer")
        if "SQL" in skills:
            related_topics.append("Data Analyst")
        if "React" in skills:
            related_topics.append("Frontend Developer")

        if related_topics:
            for topic in related_topics:
                st.success(f"✔ {topic}")
        else:
            st.info("Add more technical skills to get better recommendations.")

        st.markdown("---")

        # ---------------- LEARNING ROADMAP ----------------
        st.markdown("### 📚 Suggested Technologies to Learn")

        suggestions = [
            "System Design",
            "Data Structures & Algorithms",
            "Cloud (AWS / Azure)",
            "Docker & DevOps",
            "Microservices Architecture"
        ]

        for item in suggestions:
            st.write(f"• {item}")