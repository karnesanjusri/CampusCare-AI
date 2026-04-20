# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — campuscare.py
# Main entry point: Streamlit app router
# Run with:  streamlit run campuscare.py
# ═══════════════════════════════════════════════════════════════════════════════

import streamlit as st
from config import APP_NAME, APP_ICON, APP_CSS

# ─── PAGE CONFIG (must be first Streamlit call) ───────────────────────────────
st.set_page_config(
    page_title=APP_NAME,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── INJECT CSS ───────────────────────────────────────────────────────────────
st.markdown(APP_CSS, unsafe_allow_html=True)

# ─── SESSION STATE DEFAULTS ───────────────────────────────────────────────────
DEFAULTS = {
    "logged_in":        False,
    "user":             None,
    "sid":              None,
    "messages":         [],
    "conv_hist":        [],
    "friends":          [],
    "last_em_asked":    "",
    "active_page":      "chat",
}

for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─── INIT DB ──────────────────────────────────────────────────────────────────
from database import init_db
init_db()

# ─── ROUTE ────────────────────────────────────────────────────────────────────
from pages import page_auth, page_chat, page_assessment

if not st.session_state.logged_in:
    page_auth()
else:
    if st.session_state.active_page == "assessment":
        page_assessment()
    else:
        page_chat()
