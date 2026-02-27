# import streamlit as st
# import sqlite3
# import pandas as pd

# st.title("👑 Admin Dashboard")

# if st.session_state.email=="admin@gmail.com":

#     conn=sqlite3.connect("users.db")
#     df=pd.read_sql_query("SELECT * FROM users",conn)
#     conn.close()

#     st.dataframe(df)
# else:
#     st.error("Access Denied")


import streamlit as st
import sqlite3
import pandas as pd

ADMIN_EMAIL = "admin@gmail.com"

# -------- PROTECT PAGE --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("app.py")

if st.session_state.email != ADMIN_EMAIL:
    st.error("🚫 Access Denied. Admin Only.")
    st.stop()

st.title("👑 Admin Dashboard")

# -------- CONNECT DATABASE --------
conn = sqlite3.connect("users.db")

# -------- USERS TABLE --------
st.subheader("📋 Registered Users")
users_df = pd.read_sql_query("SELECT id, email FROM users", conn)
st.dataframe(users_df, use_container_width=True)

st.markdown("---")

# -------- RESUME HISTORY --------
st.subheader("📄 Resume Analysis History")

history_df = pd.read_sql_query(
    "SELECT email, analysis FROM resume_history",
    conn
)

st.dataframe(history_df, use_container_width=True)

st.markdown("---")

# -------- PLATFORM STATS --------
st.subheader("📊 Platform Statistics")

total_users = len(users_df)
total_analyses = len(history_df)

col1, col2 = st.columns(2)
col1.metric("Total Users", total_users)
col2.metric("Total Resume Analyses", total_analyses)

conn.close()