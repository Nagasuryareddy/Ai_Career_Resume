

import streamlit as st
from streamlit_cookies_manager import EncryptedCookieManager
from database import init_db, register_user, login_user, verify_token
from styles import apply_styles

st.set_page_config(page_title="Career AI Enterprise", layout="wide")
apply_styles()
init_db()

# ---------- COOKIE SETUP ----------
cookies = EncryptedCookieManager(
    prefix="career_ai_",
    password="super_secret_password_123"
)

if not cookies.ready():
    st.stop()

# ---------- SESSION INIT ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "email" not in st.session_state:
    st.session_state.email = None

# ---------- AUTO LOGIN FROM COOKIE ----------
if not st.session_state.logged_in:
    if "auth_token" in cookies:
        email = verify_token(cookies["auth_token"])
        if email:
            st.session_state.logged_in = True
            st.session_state.email = email
            st.switch_page("pages/1_Dashboard.py")

# ---------- LOGIN / REGISTER PAGE ----------
if not st.session_state.logged_in:

    st.title("🚀 Career AI Enterprise Platform")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            token = login_user(email, password)
            if token:
                cookies["auth_token"] = token
                cookies.save()

                st.session_state.logged_in = True
                st.session_state.email = email

                st.success("Login Successful 🚀")
                st.switch_page("pages/1_Dashboard.py")
            else:
                st.error("Invalid credentials")

    with tab2:
        new_email = st.text_input("New Email")
        new_password = st.text_input("New Password", type="password")

        if st.button("Create Account"):
            if register_user(new_email, new_password):
                st.success("Account created successfully!")
            else:
                st.error("Email already exists")

else:
    st.switch_page("pages/1_Dashboard.py")