import streamlit as st
from interview_ai import generate_questions

st.title("🧠 Interview Preparation")

if "skills" in st.session_state:
    if st.button("Generate Questions"):
        questions=generate_questions(st.session_state.skills)
        st.write(questions)
else:
    st.warning("Analyze resume first.")