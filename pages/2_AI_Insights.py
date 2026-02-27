import streamlit as st

st.title("📊 AI Insights")

if "analysis" in st.session_state:
    st.write(st.session_state.analysis)
else:
    st.warning("Analyze resume first.")