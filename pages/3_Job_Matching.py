import streamlit as st
from job_matcher import match_jobs

st.title("🎯 Job Matching")

if "skills" in st.session_state:
    matches=match_jobs(st.session_state.skills)

    for job,score in matches.items():
        st.metric(job,f"{score}%")
else:
    st.warning("Upload resume first.")