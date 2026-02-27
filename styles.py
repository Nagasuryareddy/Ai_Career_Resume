# import streamlit as st

# def apply_styles():
#     st.markdown("""
#     <style>
#     .stApp {
#         background: linear-gradient(135deg,#1f1c2c,#928dab);
#     }
#     .glass {
#         background: rgba(255,255,255,0.1);
#         backdrop-filter: blur(10px);
#         padding:20px;
#         border-radius:15px;
#         margin-bottom:20px;
#     }
#     .stButton>button {
#         background: linear-gradient(45deg,#ff512f,#dd2476);
#         color:white;
#         border-radius:10px;
#     }
#     </style>
#     """, unsafe_allow_html=True)


# import streamlit as st

# def apply_styles():
#     st.markdown("""
#     <style>
#     .stApp {
#         background: linear-gradient(135deg, #141E30, #243B55);
#         color: white;
#     }

#     .glass-card {
#         background: rgba(255, 255, 255, 0.08);
#         backdrop-filter: blur(15px);
#         padding: 30px;
#         border-radius: 20px;
#         border: 1px solid rgba(255,255,255,0.2);
#         margin-bottom: 25px;
#         transition: 0.3s;
#     }

#     .glass-card:hover {
#         transform: scale(1.02);
#         box-shadow: 0 0 20px rgba(255,255,255,0.3);
#     }

#     .feature-box {
#         padding: 20px;
#         border-radius: 15px;
#         background: rgba(255,255,255,0.05);
#         margin-bottom: 15px;
#         transition: 0.3s;
#     }

#     .feature-box:hover {
#         background: rgba(255,255,255,0.15);
#         transform: translateY(-5px);
#     }

#     .big-title {
#         font-size: 40px;
#         font-weight: bold;
#         text-align: center;
#     }

#     .subtitle {
#         text-align: center;
#         font-size: 18px;
#         opacity: 0.8;
#     }

#     .stButton>button {
#         background: linear-gradient(45deg, #ff512f, #dd2476);
#         color: white;
#         border-radius: 12px;
#         height: 3em;
#         font-weight: bold;
#         border: none;
#     }
#     </style>
#     """, unsafe_allow_html=True)





import streamlit as st

def apply_styles():
    st.markdown("""
    <style>

    /* ---------- IMPORT GOOGLE FONT ---------- */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Poppins', sans-serif;
    }

    /* ---------- ANIMATED BACKGROUND ---------- */
    .stApp {
        background: linear-gradient(-45deg, #141E30, #243B55, #1f4037, #99f2c8);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        color: white;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* ---------- SIDEBAR ---------- */
    section[data-testid="stSidebar"] {
        background: rgba(0,0,0,0.6);
        backdrop-filter: blur(15px);
        border-right: 1px solid rgba(255,255,255,0.1);
    }

    /* ---------- GLASS CARD ---------- */
    .glass-card {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(20px);
        padding: 25px;
        border-radius: 20px;
        border: 1px solid rgba(255,255,255,0.2);
        box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        transition: all 0.3s ease-in-out;
    }

    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.6);
    }

    /* ---------- BUTTON STYLING ---------- */
    .stButton>button {
        background: linear-gradient(45deg, #ff512f, #dd2476);
        color: white;
        border-radius: 12px;
        height: 3em;
        font-weight: 600;
        border: none;
        transition: 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }

    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 20px rgba(0,0,0,0.5);
    }

    /* ---------- INPUT FIELDS ---------- */
    .stTextInput>div>div>input {
        border-radius: 12px;
        padding: 10px;
        background-color: rgba(255,255,255,0.1);
        color: white;
        border: 1px solid rgba(255,255,255,0.2);
    }

    .stTextInput>div>div>input:focus {
        border: 1px solid #ff512f;
        box-shadow: 0 0 8px #ff512f;
    }

    /* ---------- FILE UPLOADER ---------- */
    .stFileUploader {
        background: rgba(255,255,255,0.08);
        padding: 15px;
        border-radius: 15px;
        border: 1px dashed rgba(255,255,255,0.3);
    }

    /* ---------- METRIC CARDS ---------- */
    div[data-testid="metric-container"] {
        background: rgba(255,255,255,0.08);
        border-radius: 15px;
        padding: 15px;
        border: 1px solid rgba(255,255,255,0.2);
        box-shadow: 0 5px 20px rgba(0,0,0,0.3);
    }

    /* ---------- SCROLLBAR ---------- */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-thumb {
        background: #ff512f;
        border-radius: 10px;
    }

    /* ---------- SUCCESS & ALERT BOXES ---------- */
    .stAlert {
        border-radius: 12px;
    }

    /* ---------- EXPANDER ---------- */
    details {
        background: rgba(255,255,255,0.05);
        padding: 10px;
        border-radius: 10px;
    }

    </style>
    """, unsafe_allow_html=True)