import streamlit as st
from history_manager import get_history

st.title("📌 Resume History")

history=get_history(st.session_state.email)

for record in history:
    st.write(record[0])